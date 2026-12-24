# saas-3d-studio

An AI agent skill for building, editing, sound-designing, verifying, and exporting **3D + crisp UI SaaS product showcase videos, launch films, and performance ads** using deterministic code-to-video pipelines.

![Acme Flow 3D + UI SaaS Showcase Preview](./examples/acme-flow/preview.gif)

**[▶ Download 1080p MP4 with real CC0 SFX](./examples/acme-flow/demo-16x9.mp4)** · **[Contact Sheet (QC)](./examples/acme-flow/sheet.jpg)** · **[Full 1–5 Worked Example](./examples/README.md)**

## Why It's Different

- **Hybrid 3D + Crisp UI:** True 3D depth (Three.js PBR lighting, isometric exploded stacks, card dives, contact shadows) paired with `2×–4×` supersampled UI textures so text stays sharp down to mobile width.
- **One Continuous Morphing World:** Causal transitions (zoom-through button, shape morph, carry-across, edge-on orbit swap, colour flood, iris-from-click) — no lazy cross-dissolves.
- **Deterministic Frame Engine:** Every frame is a pure function of time `t` (`renderAt(t)`, `hf-seek`, or `useCurrentFrame()`), with seeded PRNG (`mulberry32`) and single-source `BEATS`/`EVENTS` timing.
- **Conversion & A/B Ready:** Hook→CTA arcs, 7 tone presets, validated CSV → JSON variant testing (`scripts/csv_to_variants.py`), and multi-aspect safe zones (`16:9`, `9:16`, `4:5`, `1:1`).
- **Measured Sound & QA:** Beat-grid alignment against kicks, real licensed SFX, AAC offset compensation, `-14` / `-16 LUFS` targets, and automated MP4 verification (`scripts/verify_video.py`).

## Quick Start & Full Guide

See **[HOW_TO_USE.md](./HOW_TO_USE.md)** for full setup on Windows/macOS/Linux, install commands for **Antigravity, OpenAI Codex, Claude Code, Cursor, Gemini CLI, and web chats**, copy-paste prompts, and troubleshooting.

See **[examples/README.md](./examples/README.md)** for a complete **1–5 worked example** (**Acme Flow** — Brief/Beat Sheet, A/B CSV + Props, Runnable 3D+UI Stage, QC Walkthrough, and Hybrid AI Prompt Pack).

## Structure

```text
saas-3d-studio/
├── SKILL.md                         # Master 7-stage orchestrator & track selector
├── HOW_TO_USE.md                    # Complete step-by-step guide & copy-paste prompts
├── references/
│   ├── architecture-3d-ui.md        # Three.js, GL3D, Isometric 2.5D, crisp UI rasterization
│   ├── motion-and-editing.md        # Camera grammar, 9 causal transitions, kinetic type, easing
│   ├── ad-and-conversion.md         # Hook→CTA arcs, tone presets, CSV A/B matrix, safe zones, AI spine
│   ├── sound-and-sync.md            # Beat sync, real SFX map, VO budgets, LUFS/dBTP, licences
│   └── qa-and-skill-map.md          # Aesthetic rules (R/Q/S/C/P), P0/P1/P2 audit, sibling skill map
├── templates/
│   └── studio-stage.html            # Zero-build Three.js + 2× CanvasTexture SaaS showcase starter
└── scripts/
    ├── render_video.mjs             # Standalone HTML → MP4 renderer (Chrome/puppeteer-core + FFmpeg)
    ├── verify_video.py              # ffprobe + stereo/mono LUFS/TP + contact sheet + poster bake
    └── csv_to_variants.py           # A/B CSV validator & props/<id>.json generator
```

## Installation

Copy or clone this folder into your AI tool's skills directory:

- **Antigravity / Gemini CLI:** `~/.gemini/config/skills/saas-3d-studio/`
- **OpenAI Codex CLI:** `~/.codex/skills/saas-3d-studio/`
- **Claude Code:** `~/.claude/skills/saas-3d-studio/`
- **Cursor / Workspace-local:** `.agents/skills/saas-3d-studio/`

## Quick Usage

### 1. Preview the 3D + UI Starter Template
Open `templates/studio-stage.html` in a browser (supports `?t=4.2` to freeze an exact frame and `?scale=2` for 4K).

### 2. Generate Validated A/B Ad Variants
```bash
python scripts/csv_to_variants.py variants.csv props/ --check-single-var hook
```

### 3. Verify an Exported MP4
Requires `ffmpeg` and `ffprobe` on `PATH` (Python 3.10+, standard library only):
```bash
python scripts/verify_video.py out/final.mp4 --out-dir out/qc --target-lufs -14 --bake-poster
```

## Requirements

- `python` 3.10+ (scripts use standard library only)
- `ffmpeg` and `ffprobe` on `PATH`
- Optional runtimes for full video renders: `node` 18+, HyperFrames, Remotion, or headless Chromium

## License

MIT — see [LICENSE](./LICENSE).
