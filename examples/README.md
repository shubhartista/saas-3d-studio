# Examples

![Acme Flow 3D + UI SaaS Showcase Preview](./acme-flow/preview.gif)

> **Rendered directly on PC** with `scripts/render_video.mjs` (`1920×1080`, `30fps`, `15.0s`, real CC0 SFX, zero AI video generation):
> **[▶ demo-16x9.mp4](./acme-flow/demo-16x9.mp4)** · **[Poster Frame](./acme-flow/poster.jpg)** · **[16-Frame Contact Sheet](./acme-flow/sheet.jpg)** · **[SFX Credits](./acme-flow/CREDITS.txt)**

A complete, end-to-end **1–5 worked example** using the fictional SaaS product **Acme Flow** (automated CI/CD & release tracker):

| # | Example | File | What It Demonstrates |
|---|---|---|---|
| **1** | **Brief & Beat Sheet (15s Launch)** | [`acme-flow/SPEC.md`](./acme-flow/SPEC.md) | Real design tokens, tone/intensity lock, timecoded `0–15s` beat sheet, causal morph transitions, SFX cues, and `16:9` → `9:16` safe spine |
| **2** | **A/B Performance Ad CSV → Props** | [`acme-flow/variants.csv`](./acme-flow/variants.csv) + [`acme-flow/props/`](./acme-flow/props/) | 3 isolated single-variable hook tests with Hook→CTA message matching, validated by `scripts/csv_to_variants.py` |
| **3** | **Runnable 3D + Crisp UI Stage** | [`acme-flow/index.html`](./acme-flow/index.html) | Self-contained Three.js PBR + `2×` supersampled UI dashboard showcase with exploded isometric layers, click-to-deploy state, and dead-center end card |
| **4** | **Verify & QC Walkthrough** | [`acme-flow/verify-checklist.md`](./acme-flow/verify-checklist.md) | Exact PowerShell commands for `verify_video.py`, sample `qc_report.json` output, P0/P1/P2 audit format, and 5 headphone-check timestamps |
| **5** | **Hybrid AI Shot + Code End Card** | [`acme-flow/ai-hybrid-prompts.md`](./acme-flow/ai-hybrid-prompts.md) | Canonical asset prompt + locked 17-slot live-action video prompt (`NO ON-SCREEN TEXT`) paired with a crisp code-rendered end card |

## Try it locally right now

```powershell
# 1. Open the 3D + UI demo in Chrome/Edge (supports ?t=4.2 and ?scale=2 for 4K)
Start-Process "examples\acme-flow\index.html"

# 2. Re-run the A/B CSV validator
python scripts\csv_to_variants.py examples\acme-flow\variants.csv examples\acme-flow\props --check-single-var hook

# 3. Verify any exported MP4
python scripts\verify_video.py out\acme-flow-16x9.mp4 --out-dir out\qc --target-lufs -14 --bake-poster
```
