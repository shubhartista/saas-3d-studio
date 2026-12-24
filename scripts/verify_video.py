#!/usr/bin/env python3
"""
verify_video.py — Automated QC & verification for rendered SaaS 3D / ad videos.

Checks the ACTUAL exported MP4 (never an intermediate WAV):
  1. ffprobe stream specs (resolution, fps, codec, pix_fmt, duration, audio)
  2. Stereo AND mono integrated LUFS + true peak via ffmpeg ebur128
  3. Frame 0 brightness/variance check (flags empty/black thumbnail frame)
  4. Scene cut detection (select='gt(scene,0.3)')
  5. Timestamped contact sheet (sheet.jpg) + cut seam strips
  6. Optional sharpest poster frame extraction + frame-0 bake

Usage:
  python verify_video.py out/final.mp4 --out-dir out/qc --target-lufs -14
  python verify_video.py out/final.mp4 --out-dir out/qc --target-lufs -16 --bake-poster
"""

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def check_bins():
    for b in ("ffmpeg", "ffprobe"):
        if not shutil.which(b):
            sys.exit(f"ERROR: '{b}' not found on PATH.")


def probe(video_path: Path):
    res = run([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(video_path),
    ])
    if res.returncode != 0:
        sys.exit(f"ERROR: ffprobe failed:\n{res.stderr}")
    data = json.loads(res.stdout)
    vstream = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    astream = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    fmt = data.get("format", {})

    def parse_fps(val):
        if not val or val == "0/0":
            return 0.0
        if "/" in val:
            n, d = val.split("/")
            return float(n) / float(d) if float(d) else 0.0
        return float(val)

    return {
        "file": str(video_path),
        "duration_s": round(float(fmt.get("duration", 0.0)), 3),
        "size_mb": round(int(fmt.get("size", 0)) / (1024 * 1024), 2),
        "video": None if not vstream else {
            "codec": vstream.get("codec_name"),
            "pix_fmt": vstream.get("pix_fmt"),
            "width": int(vstream.get("width", 0)),
            "height": int(vstream.get("height", 0)),
            "fps": round(parse_fps(vstream.get("avg_frame_rate") or vstream.get("r_frame_rate")), 3),
        },
        "audio": None if not astream else {
            "codec": astream.get("codec_name"),
            "sample_rate": int(astream.get("sample_rate", 0)),
            "channels": int(astream.get("channels", 0)),
        },
    }


def measure_loudness(video_path: Path, mono: bool = False):
    cmd = ["ffmpeg", "-nostats", "-i", str(video_path)]
    if mono:
        cmd += ["-ac", "1"]
    cmd += ["-af", "ebur128=peak=true", "-f", "null", "-"]
    res = run(cmd)
    txt = res.stderr
    i_match = re.findall(r"I:\s*(-?\d+(?:\.\d+)?)\s*LUFS", txt)
    tp_match = re.findall(r"Peak:\s*(-?\d+(?:\.\d+)?)\s*dBFS", txt)
    lra_match = re.findall(r"LRA:\s*(-?\d+(?:\.\d+)?)\s*LU", txt)
    return {
        "integrated_lufs": float(i_match[-1]) if i_match else None,
        "true_peak_dbfs": float(tp_match[-1]) if tp_match else None,
        "lra_lu": float(lra_match[-1]) if lra_match else None,
    }


def detect_cuts(video_path: Path, threshold: float = 0.3):
    res = run([
        "ffmpeg", "-v", "info", "-i", str(video_path),
        "-vf", f"select='gt(scene,{threshold})',showinfo",
        "-f", "null", "-",
    ])
    times = [round(float(m), 3) for m in re.findall(r"pts_time:(\d+(?:\.\d+)?)", res.stderr)]
    return times


def check_frame0(video_path: Path, out_dir: Path):
    f0 = out_dir / "frame0.png"
    res = run([
        "ffmpeg", "-y", "-v", "error", "-i", str(video_path),
        "-frames:v", "1", str(f0),
    ])
    if res.returncode != 0 or not f0.exists():
        return {"ok": False, "reason": "Could not extract frame 0"}

    # Check mean luma via ffmpeg signalstats (no extra Python deps required!)
    sres = run([
        "ffmpeg", "-v", "error", "-i", str(f0),
        "-vf", "signalstats,metadata=print:file=-", "-f", "null", "-",
    ])
    yavg = re.search(r"lavfi\.signalstats\.YAVG=(\d+(?:\.\d+)?)", sres.stdout)
    val = float(yavg.group(1)) if yavg else None
    is_black = val is not None and val < 18.0
    return {
        "ok": not is_black,
        "path": str(f0),
        "yavg": round(val, 2) if val is not None else None,
        "flag": "BLACK_OR_NEAR_EMPTY_FRAME_0" if is_black else "OK",
    }


def make_contact_sheet(video_path: Path, duration_s: float, out_dir: Path, cols: int = 4, frames: int = 16):
    sheet = out_dir / "sheet.jpg"
    rows = math.ceil(frames / cols)
    fps = max(0.05, frames / max(duration_s, 0.5))
    vf = (
        f"fps={fps:.4f},scale=480:-1,"
        f"tile={cols}x{rows}:margin=6:padding=4:color=0x111827"
    )
    res = run([
        "ffmpeg", "-y", "-v", "error", "-i", str(video_path),
        "-vf", vf, "-frames:v", "1", "-q:v", "3", str(sheet),
    ])
    return str(sheet) if res.returncode == 0 and sheet.exists() else None


def extract_cut_strips(video_path: Path, cuts: list, duration_s: float, out_dir: Path, limit: int = 6):
    created = []
    for idx, ct in enumerate(cuts[:limit]):
        out = out_dir / f"cut_{idx + 1:02d}_{ct:.2f}s.jpg"
        t_start = max(0.0, ct - 0.2)
        t_mid = min(duration_s, ct)
        t_end = min(duration_s, ct + 0.2)
        # Extract 3 seam frames and hstack
        tmp_imgs = []
        for j, ts in enumerate((t_start, t_mid, t_end)):
            p = out_dir / f"_tmp_c{idx}_{j}.png"
            run(["ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.3f}", "-i", str(video_path), "-frames:v", "1", "-vf", "scale=480:-1", str(p)])
            if p.exists():
                tmp_imgs.append(p)
        if len(tmp_imgs) == 3:
            cmd = ["ffmpeg", "-y", "-v", "error"]
            for p in tmp_imgs:
                cmd += ["-i", str(p)]
            cmd += ["-filter_complex", "hstack=inputs=3", "-q:v", "3", str(out)]
            if run(cmd).returncode == 0 and out.exists():
                created.append(str(out))
        for p in tmp_imgs:
            p.unlink(missing_ok=True)
    return created


def bake_poster(video_path: Path, duration_s: float, out_dir: Path, poster_time: float = None):
    poster = out_dir / "poster.jpg"
    ts = poster_time if poster_time is not None else round(duration_s * 0.42, 3)
    res = run([
        "ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.3f}",
        "-i", str(video_path), "-frames:v", "1", "-q:v", "2", str(poster),
    ])
    if res.returncode != 0 or not poster.exists():
        return None

    baked = out_dir / f"{video_path.stem}_poster.mp4"
    # Replace ONLY frame 0 without shifting duration or adding extra frames
    b_res = run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(video_path), "-i", str(poster),
        "-filter_complex", "[0:v][1:v]overlay=0:0:enable='eq(n,0)'[v]",
        "-map", "[v]", "-map", "0:a?",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", "-c:a", "copy",
        str(baked),
    ])
    return {
        "poster_jpg": str(poster),
        "poster_time_s": ts,
        "baked_mp4": str(baked) if b_res.returncode == 0 and baked.exists() else None,
    }


def main():
    ap = argparse.ArgumentParser(description="Verify exported SaaS 3D / ad MP4 files.")
    ap.add_argument("video", help="Path to exported MP4 file")
    ap.add_argument("--out-dir", default="out/qc", help="Output folder for QC artifacts")
    ap.add_argument("--target-lufs", type=float, default=-14.0, help="Target integrated LUFS (-14 desktop, -16 mobile)")
    ap.add_argument("--max-peak", type=float, default=-1.5, help="Max true peak dBFS (-1.5 desktop, -4.0 mobile)")
    ap.add_argument("--cut-threshold", type=float, default=0.3, help="Scene cut threshold")
    ap.add_argument("--bake-poster", action="store_true", help="Extract poster.jpg & bake as frame 0 copy")
    ap.add_argument("--poster-time", type=float, default=None, help="Override poster timestamp in seconds")
    args = ap.parse_args()

    check_bins()
    video_path = Path(args.video).resolve()
    if not video_path.exists():
        sys.exit(f"ERROR: Video not found: {video_path}")

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    info = probe(video_path)
    if not info["video"]:
        sys.exit("ERROR: No video stream found.")

    flags = []
    if info["video"]["pix_fmt"] != "yuv420p":
        flags.append(f"WARN: pix_fmt is {info['video']['pix_fmt']} (expected yuv420p for social/web)")

    audio_stereo = None
    audio_mono = None
    if info["audio"]:
        audio_stereo = measure_loudness(video_path, mono=False)
        audio_mono = measure_loudness(video_path, mono=True)
        lufs = audio_stereo.get("integrated_lufs")
        tp = audio_stereo.get("true_peak_dbfs")
        if lufs is not None and abs(lufs - args.target_lufs) > 1.5:
            flags.append(f"WARN: Stereo LUFS {lufs} deviates from target {args.target_lufs}")
        if tp is not None and tp > args.max_peak:
            flags.append(f"WARN: Stereo true peak {tp} dBFS exceeds ceiling {args.max_peak} dBFS")
    else:
        flags.append("INFO: Silent video (no audio stream)")

    frame0 = check_frame0(video_path, out_dir)
    if not frame0["ok"]:
        flags.append("WARN: Frame 0 appears dark/empty (check social thumbnail!)")

    cuts = detect_cuts(video_path, args.cut_threshold)
    sheet = make_contact_sheet(video_path, info["duration_s"], out_dir)
    cut_strips = extract_cut_strips(video_path, cuts, info["duration_s"], out_dir)
    poster = bake_poster(video_path, info["duration_s"], out_dir, args.poster_time) if args.bake_poster else None

    report = {
        "specs": info,
        "frame0": frame0,
        "audio_stereo": audio_stereo,
        "audio_mono": audio_mono,
        "detected_cuts_s": cuts,
        "contact_sheet": sheet,
        "cut_strips": cut_strips,
        "poster": poster,
        "flags": flags,
        "note": "Audio was measured objectively, NOT heard. Human headphone check required.",
    }

    report_path = out_dir / "qc_report.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"QC Report: {report_path}")
    print(f"  Video : {info['video']['width']}x{info['video']['height']} @ {info['video']['fps']} fps | {info['video']['codec']} ({info['video']['pix_fmt']}) | {info['duration_s']}s | {info['size_mb']} MB")
    print(f"  Frame0: {frame0['flag']} (YAVG={frame0.get('yavg')})")
    if audio_stereo:
        print(f"  Audio : stereo {audio_stereo['integrated_lufs']} LUFS / TP {audio_stereo['true_peak_dbfs']} dBFS | mono {audio_mono['integrated_lufs']} LUFS / TP {audio_mono['true_peak_dbfs']} dBFS")
    else:
        print("  Audio : none (silent)")
    print(f"  Cuts  : {len(cuts)} detected -> {cuts[:8]}")
    print(f"  Sheet : {sheet}")
    if poster:
        print(f"  Poster: {poster['poster_jpg']} (baked: {poster['baked_mp4']})")
    if flags:
        print("  Flags :")
        for fl in flags:
            print(f"    - {fl}")
    else:
        print("  Flags : NONE (all automated checks clean)")


if __name__ == "__main__":
    main()
