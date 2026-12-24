# Example 4 — Automated QC & Harsh-Director Audit (`verify_video.py`)

## 1. Commands to Run After Exporting

**YouTube / Web Master (`16:9`):**
```powershell
python scripts\verify_video.py out\acme-flow-16x9.mp4 --out-dir out\qc-16x9 --target-lufs -14 --max-peak -1.5 --bake-poster
```

**Reels / TikTok / Shorts (`9:16`):**
```powershell
python scripts\verify_video.py out\acme-flow-9x16.mp4 --out-dir out\qc-9x16 --target-lufs -16 --max-peak -4.0 --bake-poster
```

## 2. Example Pass Targets (`out/qc-16x9/qc_report.json`)

```json
{
  "specs": {
    "duration_s": 15.0,
    "video": { "codec": "h264", "pix_fmt": "yuv420p", "width": 1920, "height": 1080, "fps": 30.0 },
    "audio": { "codec": "aac", "sample_rate": 48000, "channels": 2 }
  },
  "frame0": { "ok": true, "flag": "OK" },
  "audio_stereo": { "integrated_lufs": -14.1, "true_peak_dbfs": -1.8, "lra_lu": 6.4 },
  "audio_mono": { "integrated_lufs": -14.3, "true_peak_dbfs": -2.0, "lra_lu": 6.4 },
  "flags": []
}
```

## 3. Sample P0 / P1 / P2 Visual Audit Format

```text
P0  t=7.75s · baseCard canvas · Button label clips right edge at 9:16 → widen pill padding +16px · keep KPI font unchanged
P1  t=9.80s · assemble beat  · 0.25s settle feels rushed before end card → extend hold +0.3s · keep click frame at 7.75s
P2  t=12.4s · endCard CTA    · Subtle hover sheen spills 2px outside radius → clip with overflow:hidden · keep brand lockup
```

## 4. Five Headphone-Check Timestamps (Human Review)

Audio is **measured, not heard** by the AI. Always listen at these 5 riskiest points on headphones:
1. `0.05s` — opening `hook.in` whoosh (no harsh pop on frame 0)
2. `2.95–3.25s` — 3 staggered layer pops (alternating takes, not robotic)
3. `7.75s` — `cursor.click` switch lines up **exactly** with button turning green (`±1 frame`)
4. `9.80s` — riser ends cleanly right before `drop.assemble` impact (no mud/clipping)
5. `12.35–15.0s` — end-card lock note decays smoothly into silence
