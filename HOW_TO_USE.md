# How to Use `saas-3d-studio`

A complete, copy-paste guide to using **`saas-3d-studio`** directly on your PC with **Antigravity, OpenAI Codex, Claude Code, Cursor, Gemini CLI, VS Code**, or web-only AI chats.

---

## 1. What You Need on Your PC

| Tool | Required? | Purpose | Quick Check |
|---|---|---|---|
| **Python 3.10+** | Yes | Runs `verify_video.py` and `csv_to_variants.py` (standard library only — zero `pip` installs) | `python --version` |
| **FFmpeg + FFprobe** | Yes | Probes specs, measures LUFS/peaks, generates contact sheets, bakes poster frames, encodes MP4 | `ffmpeg -version` |
| **Node.js 18+** | Recommended | Needed for HyperFrames, Remotion, or headless Playwright MP4 rendering | `node -v` |
| **Chrome or Edge** | Recommended | Previews `templates/studio-stage.html` and powers headless frame captures | Open browser |

### Install missing tools (if any)

**Windows (PowerShell):**
```powershell
winget install Python.Python.3.12
winget install Gyan.FFmpeg
winget install OpenJS.NodeJS.LTS
```

**macOS:**
```bash
brew install python ffmpeg node
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update && sudo apt install -y python3 ffmpeg nodejs npm
```

---

## 2. Install in Any AI Tool

Clone the repo once (or clone directly into each tool's skills folder):

### Antigravity / Gemini CLI
**Windows (PowerShell):**
```powershell
git clone https://github.com/shubhartista/saas-3d-studio.git "$env:USERPROFILE\.gemini\config\skills\saas-3d-studio"
```
**macOS / Linux:**
```bash
git clone https://github.com/shubhartista/saas-3d-studio.git ~/.gemini/config/skills/saas-3d-studio
```

### OpenAI Codex CLI
**Windows (PowerShell):**
```powershell
git clone https://github.com/shubhartista/saas-3d-studio.git "$env:USERPROFILE\.codex\skills\saas-3d-studio"
```
**macOS / Linux:**
```bash
git clone https://github.com/shubhartista/saas-3d-studio.git ~/.codex/skills/saas-3d-studio
```

### Claude Code
**Windows (PowerShell):**
```powershell
git clone https://github.com/shubhartista/saas-3d-studio.git "$env:USERPROFILE\.claude\skills\saas-3d-studio"
```
**macOS / Linux:**
```bash
git clone https://github.com/shubhartista/saas-3d-studio.git ~/.claude/skills/saas-3d-studio
```

### Cursor / Windsurf / VS Code Copilot / Any Project Repo
Put it inside your project folder under `.agents/skills/`:
```powershell
git clone https://github.com/shubhartista/saas-3d-studio.git .agents\skills\saas-3d-studio
```
Or point your agent straight at `SKILL.md`:
> *"Read `.agents/skills/saas-3d-studio/SKILL.md` and follow its workflow for this project."*

### Web-Only AI Chats (ChatGPT / Claude in browser)
Web chats cannot run FFmpeg or render MP4s on your PC, but you can still use them for **storyboarding, copy, beat sheets, HTML/Three.js code, and AI prompt packs**:
1. Upload `SKILL.md` + the relevant file from `references/`.
2. Ask the AI to generate your `SPEC.md`, beat sheet, `studio-stage.html`, or `variants.csv`.
3. Save the output locally on your PC and run the scripts in Section 4 below.

### How to update later
```powershell
git -C "$env:USERPROFILE\.gemini\config\skills\saas-3d-studio" pull
```
*(Swap `.gemini\config\skills` for `.codex\skills` or `.claude\skills` as needed.)*

---

## 3. Ready-to-Use AI Prompts (Copy & Paste)

Replace the bracketed `[...]` parts with your product details.

### A. 15–30s SaaS 3D + UI Launch Video
```text
Use the saas-3d-studio skill to build a [20]-second 3D + crisp UI launch video for [Product Name].
- Website / app folder: [URL or local path]
- Audience: [who it's for]
- Core outcome: [what it saves or achieves, in plain words]
- Brand colors: BG [hex], Accent [hex], Font [font name]
- Tone: [polished | cinematic | app-store | default | deadpan | yc-parody | chaotic]
- Aspect ratios: [16:9 and 9:16]
- CTA: [exact button text + URL]

Start with the brief, real design tokens, and timecoded beat sheet before building. Keep UI text razor sharp (2x-4x), use causal morph transitions (no cross-dissolves), and run verify_video.py on the exported MP4.
```

### B. Performance Ads (Multi-Aspect + Hook-to-CTA)
```text
Use saas-3d-studio (ad-and-conversion.md) to create a 15-second paid social ad for [Product Name].
- Hook trigger must land in under 1.7 seconds.
- Message-match the hook and CTA.
- Build a 16:9 master with a center 1:1 title-safe spine, then re-layout natively for 9:16 (Reels/TikTok safe zones clear) and 4:5 (Meta Feed).
- Target loudness: -16 LUFS, true peak <= -4 dBFS for phone speakers.
```

### C. Batch A/B Ad Variants from a CSV
```text
Use saas-3d-studio to generate a 5-variant hook test CSV for [Product Name] (only the hook varies; hold benefit, proof, and CTA constant).
Validate it with scripts/csv_to_variants.py --check-single-var hook, verify 1 variant across 9:16 + 4:5 + 1:1, then prepare the batch render props.
```

### D. Exploded 3D Isometric Explainer
```text
Use saas-3d-studio (architecture-3d-ui.md) to build an exploded isometric 3D diagram explaining how [Product Name] works across these 4 layers: [Layer 1, Layer 2, Layer 3, Layer 4].
Drive separation with one shared gap scalar, shade top-light / left-mid / right-dark, stagger bottom-to-top, and land dead-center on the logo + CTA for 2 seconds.
```

### E. Verify, Fix & Polish an Existing Video
```text
Use saas-3d-studio (qa-and-skill-map.md + sound-and-sync.md) to audit [path/to/video.mp4]:
1. Run scripts/verify_video.py --target-lufs -14 --bake-poster.
2. Inspect sheet.jpg and cut seam strips.
3. Give me a ranked P0/P1/P2 fix list (frame timestamp, problem, exact fix).
4. List the 5 riskiest timestamps for me to check with headphones.
```

### F. Hybrid AI Live-Action + Crisp Code End Card
```text
Use saas-3d-studio (ad-and-conversion.md section 5) to write:
1. Canonical asset prompts (style key, empty location plate, product sheet)
2. 17-slot locked video prompts for each live-action shot (NO ON-SCREEN TEXT inside AI video)
3. A crisp code-rendered end card template with our logo + CTA.
```

---

## 4. Direct Local Commands (Run on Your PC)

### Preview & customize the 3D + UI starter template
1. Copy `templates/studio-stage.html` into your project folder:
   ```powershell
   Copy-Item "$env:USERPROFILE\.gemini\config\skills\saas-3d-studio\templates\studio-stage.html" ".\my-video.html"
   ```
2. Edit the two blocks at the top of `my-video.html`:
   - **`CONFIG`** — `brand`, `tagline`, `hook`, `feature1`, `feature2`, `cta`, `accentHex`, `metrics`
   - **`BEATS`** — timestamps in seconds (`hook`, `explode`, `uiFocus`, `assemble`, `endCard`). `window.EVENTS` stays automatically synced to `BEATS`.
3. Open `my-video.html` in Chrome/Edge:
   - Live loop: `my-video.html`
   - Freeze an exact frame: `my-video.html?t=4.2`
   - 4K canvas scale (`3840x2160`): `my-video.html?scale=2&t=7.5`

### Validate an A/B ad CSV and build `props/*.json`
Create `variants.csv`:
```csv
id,hook,benefit,proof,cta
v1,Stop losing 2 hours a day,Automate your releases,312 hrs saved/mo,Save 2 hours — try free
v2,Most dashboards hide delays,Automate your releases,312 hrs saved/mo,Save 2 hours — try free
```
Run:
```powershell
python "$env:USERPROFILE\.gemini\config\skills\saas-3d-studio\scripts\csv_to_variants.py" variants.csv props/ --check-single-var hook
```
*(If two columns change at once, the script exits with an error so your A/B test stays clean.)*

### Verify any exported MP4 (automated QC + poster bake)
For **YouTube / Web / Desktop** (`-14 LUFS`, `<= -1.5 dBTP`):
```powershell
python "$env:USERPROFILE\.gemini\config\skills\saas-3d-studio\scripts\verify_video.py" out/final.mp4 --out-dir out/qc --target-lufs -14 --max-peak -1.5 --bake-poster
```

For **Reels / TikTok / Shorts / Mobile** (`-16 LUFS`, `<= -4.0 dBFS`):
```powershell
python "$env:USERPROFILE\.gemini\config\skills\saas-3d-studio\scripts\verify_video.py" out/final-9x16.mp4 --out-dir out/qc-9x16 --target-lufs -16 --max-peak -4.0 --bake-poster
```

Outputs created in `out/qc/`:
- `qc_report.json` — codec, resolution, fps, duration, stereo **and** mono LUFS/true peak, frame-0 luma, detected cuts, and flags
- `sheet.jpg` — timestamped contact sheet for fast visual review
- `cut_XX_*.jpg` — seam strips (`-0.2s`, cut, `+0.2s`) around detected hard cuts
- `poster.jpg` & `*_poster.mp4` — poster thumbnail baked cleanly onto frame 0 without changing duration

---

## 5. Which Build Track Should You Pick?

| Goal | Recommended Track | Standalone? |
|---|---|---|
| Quick browser 3D + UI demo / 4K still sequence | **Track B:** `templates/studio-stage.html` | Yes (needs internet once for Three.js CDN) |
| Editable timeline + Studio preview + audio mixing | **Track A:** HyperFrames HTML | Uses optional `hyperframes` skill/CLI |
| Batch CSV → dozens of A/B ads / SaaS shot cards | **Track C:** Remotion React | Uses Remotion project (`video-shotcraft` / `ad-creative-video` optional) |
| Real app footage, talking-head B-roll, or AI plates | **Track D:** Hybrid FFmpeg + AI prompts | Works with FFmpeg + any AI image/video generator |

> **Note:** Sibling skill paths listed in `references/qa-and-skill-map.md` and `references/sound-and-sync.md` are **optional enhancements**. If they aren't installed on your PC, the core workflow, templates, and Python scripts still work normally.

---

## 6. Quick Troubleshooting

| Problem | Fix |
|---|---|
| `ffmpeg` or `ffprobe` not found | Install FFmpeg (`winget install Gyan.FFmpeg` on Windows) and open a **new** terminal |
| Blurry text inside 3D cards | Use `2×–4×` screenshots, supersample `CanvasTexture` by `2×`, and zoom via CSS `zoom` (not `transform: scale`) |
| Frame 0 flagged black/empty | Start motion/hero element visible at `t=0`, or bake your best frame with `--bake-poster` |
| Audio too loud / quiet / clipping | Re-encode audio with two-pass FFmpeg `loudnorm` (see `references/sound-and-sync.md` §5) and re-run `verify_video.py` |
| TikTok/Reels UI covers captions | Keep critical text out of top `220–250px`, bottom `380–420px`, and TikTok right `140px` |
| `studio-stage.html` blank offline | `three@0.170.0` loads from jsDelivr CDN; connect once or vendor the JS module locally |
| `csv_to_variants.py` exits with "Confounded A/B test" | Hold all columns constant except the one you passed to `--check-single-var` |
