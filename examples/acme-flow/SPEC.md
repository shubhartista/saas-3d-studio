# Example 1 — `SPEC.md`: Acme Flow 15s 3D + UI Launch Video

> Fictional sample product built to show every decision locked **before** rendering.

## 1. Brief & Direction

| Field | Locked Value |
|---|---|
| Product | **Acme Flow** — automated release & deploy pipeline |
| Audience | Engineering leads & indie SaaS founders |
| Outcome | Cut manual release coordination; deploy in `1m 14s` |
| Runtime | `15.0s` (`450 frames @ 30fps`) |
| Tone & Intensity | `polished` · Level `3` (Launch Balanced) |
| Master & Cutdowns | `16:9` (`1920x1080`, center `1:1` spine `x: 420–1500`) + `9:16` (`1080x1920` re-layout) |
| Loudness Target | `-14 LUFS / <= -1.5 dBTP` (web/YouTube) · `-16 LUFS / <= -4 dBFS` (Reels/TikTok) |
| CTA (Message-Matched) | `Start free — acmeflow.app` |

## 2. Design Tokens (60–30–10)

| Role | Token | Value |
|---|---|---|
| Ground (60%) | `--bg` | `#07090F` (deep slate + radial vignette) |
| Surface (30%) | `--surface` | `#101624` (anodized glass card, `border-radius: 24px`) |
| Accent (10%) | `--accent` | `#FF6B35` (one accent only; switches to `#22C55E` strictly on `Published ✓`) |
| Ink | `--ink` | `#F8FAFC` |
| Font | Primary / UI | `Inter` (600–700 display, `-0.03em` tracking; `>= 56px` caption, `>= 26px` UI at 1080p) |

**Banned defaults for this video:** cross-dissolves, flat `#000` background, handheld UI jitter, pulsing/shaking camera on every kick, emoji icons, light bleeding past rounded corners, blurred scaled-up UI textures.

## 3. Timecoded Beat Sheet (Single Source of Truth)

| # | Timecode | Beat | 3D / Camera Action | UI / Visual State | Transition Out | On-Screen Copy | SFX Cue |
|---|---|---|---|---|---|---|---|
| 1 | `0.0–2.8s` | **HOOK** | Fast `expo.out` pull-in from `(-2.6, 2.1, 12.2)` → `(-1.4, 1.05, 8.6)` | Main dashboard card visible in frame 0 (never empty/black!) | Continuous orbit sweep | *"Stop losing hours to **manual** work."* | `hook.in` whoosh (`0.05s`) + `caption.hook` pop (`0.20s`) |
| 2 | `2.8–6.2s` | **EXPLODE (3D Iso)** | Smooth sweep to `(2.35, 1.65, 9.4)`, layers lift along Z via one `gap` scalar | `Workflow Engine` & `99.98% Uptime` cards separate cleanly above base | Reverse `gap` into click focus | *"One workspace. **Every** signal live."* | `stack.explode` whoosh (`2.8s`) + 3 staggered pops (`2.95`, `3.10`, `3.25s`) |
| 3 | `6.2–9.8s` | **UI FOCUS + CLICK** | Glide front-on (`<= 6°` tilt, `z = 7.65`) so every KPI & button reads crisp | Cursor clicks **Deploy Release** at `7.75s` → flips to **Published ✓**, chart turns green | Pull back to reveal full system | *"Built for teams that **ship**."* | `ui.focus` whoosh (`6.2s`) + `cursor.click` real switch (`7.75s`) |
| 4 | `9.8–12.2s` | **ASSEMBLE (DROP)** | Smooth pull-back to `z = 11.4` | Layers snap back into dashboard slots; `>= 0.5s` settle pause | Clean scale settle | *(Visual payoff — no extra text)* | `riser.reveal` (`8.8–9.8s`, ends before hit) + `drop.assemble` impact (`9.8s`) |
| 5 | `12.2–15.0s` | **END CARD** | `0°` camera drift, dead center | `Acme Flow` wordmark + tagline + CTA pill held `2.15s` settled | Static end frame | `Acme Flow` · `Ship 3x faster with zero busywork.` · `Start free — acmeflow.app` | `endcard.lock` soft impact/note (`12.35s`) |
