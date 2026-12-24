---
name: saas-3d-studio
description: >-
  End-to-end AI director, editor, and code-to-video studio for building
  professional 3D + crisp UI SaaS product showcase videos, launch films,
  feature promos, isometric exploded explainers, and batch A/B video ads.
  Combines the strongest workflows from hyperframes, motion-design,
  video-shotcraft, threejs, motion-broll, brag, launch-video, ad-director,
  ad-creative-video, commercial-pipeline, 3d-animation, product-visuals,
  isometric-animation, logo-animation, 60fps-animation, real-sound,
  sound-effects, ffmpeg-usage, video-delivery-specs, make-the-film, and
  motion-video-director into one unified deterministic pipeline. Use when the
  user asks to build, direct, animate, edit, sound-design, verify, or batch
  export a 3D SaaS video, product showcase, app promo, launch film, UI motion
  ad, or commercial reel.
---

# SaaS 3D Studio

A unified production studio that **actually builds, edits, sound-designs, verifies, and exports** agency-grade **3D + Crisp UI SaaS product showcases and performance ads** — combining every specialized video, 3D, motion, editing, audio, and ad skill installed on this machine into one deterministic pipeline.

## Why this skill is unique: The Hybrid 3D + Crisp UI Doctrine

1. **Real UI stays razor-sharp; 3D sells depth and drama.** Capture real app screens at `2x`–`4x` native resolution (`deviceScaleFactor: 2+` or supersampled `CanvasTexture` / layout-level CSS `zoom`), never low-res textures scaled up. Hardware frames, floating card stacks, exploded isometric layers, hero objects, and camera dives live in **true 3D** (Three.js / WebGL2 `gl3d.js`); dense readable UI/tables/typing stay square or gently angled (`<= 12°` tilt, effective text `>= 26px` UI / `>= 56px` subtitle at 1080p).
2. **One continuous morphing world (no slides).** Every shot *becomes* the next via shape morphs, zoom-through-a-button, carry-across, orbit-swap at the edge-on frame, colour flood, or iris-from-click — never lazy cross-dissolves. A big cursor (`4%–7%` of frame) drives causal state changes on the exact click frame.
3. **Deterministic frame engine.** Every frame is a pure function of time `t` (`window.renderAt(t)`, HyperFrames `window.__timelines[id]` / `hf-seek`, or Remotion `useCurrentFrame()`). Seeded PRNG (`mulberry32`) only; zero `Date.now()`, unseeded `Math.random()`, timers, or `repeat: -1`.
4. **Sound leads picture, measured not guessed.** Lock music and beat grid against low-passed kicks (`< 120 Hz`) before final cut, land the hero reveal **exactly on the drop**, cap full-screen camera slams at `<= 3` per film (`>= 16` beats apart), use real licensed recordings (no game-pack bleeps), and verify LUFS/true-peak on the **exported MP4**.
5. **Conversion-engineered & multi-aspect native.** Hook lands in `< 1.7–2.0s`; every testable field (hook, benefit, proof, CTA, colours) is a data prop for `1 template × CSV = N` A/B variants with hook→CTA message match. Compose around a **center 1:1 title-safe spine** inside the 16:9 master; **re-layout** (never blind-crop) for 9:16 Reels/TikTok/Shorts and 4:5 Feed.
6. **Harsh-director self-QA before delivery.** Always inspect contact sheets, cut-seam strips (`−0.2s` to `+0.2s`), 360px phone-width stills, and `ffprobe`/LUFS measurements before calling anything done.

---

## Pick the right build track

Choose **one** rendering runtime per project based on what the film needs:

| Track | Best for | Engine | Companion skill(s) |
|---|---|---|---|
| **A. HyperFrames HTML** *(default for fast SaaS launch & editing)* | Editable timeline + Studio preview, mixed DOM UI + GSAP + Three.js + `<audio>` | HTML + GSAP + Three.js (`hf-seek`) | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` |
| **B. Standalone 3D Stage** *(zero-build, 4K deterministic)* | One-file WebGL/Three.js + crisp CanvasTexture UI panels, 12-subframe motion blur, instant `?t=` preview | [`templates/studio-stage.html`](./templates/studio-stage.html) / `motion-design` `gl3d.js` | `motion-design`, `threejs-lighting`, `threejs-postprocessing`, `isometric-animation` |
| **C. Remotion React** *(best for batch A/B ads & 124 shot cards)* | Data-driven CSV → N ads, zod-validated props, 124 battle-tested SaaS shot cards, multi-aspect batch CLI | Remotion + `@remotion/three` | `video-shotcraft`, `remotion-motion-graphics`, `ad-creative-video`, `launch-video` |
| **D. Raw Footage + AI Hybrid** *(talking head / physical product / cinema spots)* | Real URL recording, talking-head B-roll overlays, or AI-generated plates/shots blended with crisp code end cards | `cap-demo` / `motion-broll` + `ffmpeg` + AI prompt spine | `cap-demo`, `motion-broll`, `ad-director`, `commercial-pipeline`, `3d-animation`, `product-visuals` |

> **Need exact details from any installed sibling skill?** Read the skill map in [references/qa-and-skill-map.md](./references/qa-and-skill-map.md) to jump straight to its scripts, templates, or rules.

---

## End-to-End 7-Stage Pipeline

### Stage 0 — Preflight & Project Setup
1. Check local tools silently: `node -v`, `python --version`, `ffmpeg -version`, `ffprobe -version`.
2. Create a clean project folder (or reuse the user's repo):
   ```text
   <project>/
     SPEC.md          # numeric brief, banned defaults, palette tokens, shot table
     PROGRESS.md      # live phase, current version, next step (read first on resume)
     assets/          # logos (SVG/4x PNG), real UI captures (2x-4x), fonts, media
     audio/           # music track, real SFX, VO mp3, cues.json
     src/             # composition (HyperFrames / studio-stage.html / Remotion)
     out/             # previews/, sheets/, final MP4s, poster JPG, CREDITS.txt
   ```
3. Never invent product logos, dashboard data, customer names, or fake stats. Capture real UI or use clearly labeled placeholder rows (no PII/secrets).

### Stage 1 — Product Truth, Angle & Tone
1. Extract the **real design tokens** from the product/codebase: background, surface, ink, 1 accent colour (60-30-10), typography (max 2 fonts + optional mono), border radius, shadow depth, status colours.
2. Answer the **brag/ad rubric** in one table: product name, real hero outcome, 1-line hook (`< 2.0s`), 2–3 visual proofs (real UI actions, not static screenshots), payoff/offer, single message-matched CTA.
3. Lock **Tone** + **Intensity (1–5)** + **Runtime** (`6s` bumper, `15s` standard ad, `20–45s` launch film, `30–60s` explainer) + **Target Aspects** (`16:9`, `9:16`, `4:5`, `1:1`). See [references/ad-and-conversion.md](./references/ad-and-conversion.md).

### Stage 2 — Beat Sheet & Continuity Lock *(Gate)*
1. Draft the timecoded beat sheet before writing animation code:
   `# | Timecode | Beat | Real Asset / UI State | 3D/Camera Action | Morph Into Next | On-Screen Copy | SFX Cue`
2. If music is already chosen, lock the track **first** and compute `beatF(n) = round(n * fps * 60 / BPM)` (aligned to real kick transients) so the hero reveal lands **on the drop**.
3. If the user asks for an interactive/guided workflow, pause here for approval; if they asked for autonomous end-to-end delivery, log the decisions in `SPEC.md` and proceed.
4. For **physical products, characters, or AI-generated plates**, also lock the 17-slot prompt spine / canonical asset sheets using [references/ad-and-conversion.md](./references/ad-and-conversion.md) §4 before compositing them into 3D/UI scenes.

### Stage 3 — Asset Capture & 3D Scene Prep
1. **Real UI screenshots**: capture at `deviceScaleFactor: 2` (`4x` for hero zoomed widgets), strip personal info / notification badges / stale cookies, save clean element cutouts + layout coordinates.
2. **Fonts & Logos**: load verified fonts (`@font-face` / `document.fonts.ready` before frame 0) and exact SVG/4x brand marks — never emoji as icons, never redrawn logos.
3. **3D Assets**: build procedural glass/metal/device frames or load licensed GLB/glTF in Three.js with `RoomEnvironment`/HDRI + warm key + cool rim + contact shadow blob. Apply the rules in [references/architecture-3d-ui.md](./references/architecture-3d-ui.md).

### Stage 4 — Build the Hybrid 3D + UI Composition
Follow [references/architecture-3d-ui.md](./references/architecture-3d-ui.md) and [references/motion-and-editing.md](./references/motion-and-editing.md):
- Copy [`templates/studio-stage.html`](./templates/studio-stage.html) for Track B (or scaffold HyperFrames / Remotion for Tracks A/C).
- Put **all beat timestamps in one `BEATS` / `EVENTS` config** at the top of the project so re-timing moves picture AND sound together.
- Build the **5-layer depth stack** per scene: (1) textured/gradient/3D atmospheric background, (2) 3D hero hardware/cards/assets, (3) razor-sharp UI & kinetic typography, (4) restrained color grade / selective bloom, (5) subtle grain + vignette.
- Animate **only compositor-safe transforms & opacity** (`FLIP` for layout morphs, CSS `zoom` for crisp scaled 3D UI, `backdrop-filter`/shadow opacity trick for 60fps smoothness).
- Enforce **one hero focal point per frame**, **dead-center subject crosshair** on hero & end-card beats, **fast-in → hold (`>= 1s` on logo/headline, `>= 0.5s` after batch cascade)**, and **faster exits (`40–50%` shorter)**.
- For **batch A/B ads**, bind every testable field to props and expand rows with [`scripts/csv_to_variants.py`](./scripts/csv_to_variants.py).

### Stage 5 — Workprint & Visual Review Loop *(Mandatory)*
1. Render fast low-res preview stills / contact sheet across **every beat AND every cut seam** (`t_cut - 0.2s`, `t_cut`, `t_cut + 0.2s`, fastest mid-motion frame, first frame, last frame).
2. Check phone readability at **360px width**.
3. Run the P0/P1/P2 audit in [references/qa-and-skill-map.md](./references/qa-and-skill-map.md):
   - **P0** (must fix): blurry 3D text, unreadable font (`< 26px` UI / `< 56px` subtitle at 1080p), missing/clipped logo, empty frame 0, dead-end or wrong UI, NaN/black flash, broken seam, platform UI covering CTA/captions, unseeded jitter.
   - **P1** (high value): dead stretch `> 3s`, repeated animation gimmick used twice as hero, cross-dissolve instead of morph, rushed hold, camera direction reversing abruptly.
   - **P2** (polish): micro-sheen clipped to `border-radius`, tighter word stagger, color-contrast lift (`>= 4.5:1`).
4. Fix all P0s and worthwhile P1s, re-snapshot the changed range only, confirm clean.

### Stage 6 — Sound Design, Mix & Sync
Follow [references/sound-and-sync.md](./references/sound-and-sync.md):
1. Export `window.EVENTS` / `cues.json` directly from the same `BEATS` constants.
2. Source **real licensed recordings** (CC0 / Mixkit Free / verified Freesound; or `voicestudio` / ElevenLabs for VO; fallback to `motion-design/scripts/synth_sfx.py` only if offline/explicitly requested). Never ship cheesy game-pack beeps.
3. Verify music beat grid against `< 120 Hz` kicks; align drop to hero reveal; duck music `8–12 dB` under VO/typing; stagger consecutive pop/click SFX with alternating takes + stepped gain ramp.
4. Compensate AAC encoder priming offset + sample peak lag (`from = target_peak_frame - sample_lag - pipeline_offset`).
5. Master to **`-14 LUFS / <= -1.5 dBTP`** (YouTube/Web/Launch) or **`-16 LUFS / <= -4 dBFS`** (Reels/TikTok/Mobile). Deliver **both** `final.mp4` (with BGM) and `final-nobgm.mp4` (SFX-only) when music is included.

### Stage 7 — Final Render, Automated QC & Delivery
1. Render master (`1920x1080` or `3840x2160` 4K, `30fps` standard / `60fps` hyper motion / `24fps` filmic/posterized, H.264 `yuv420p` `+faststart`, AAC 48 kHz 320 kbps). Reframe natively for requested secondary aspects (`9:16`, `4:5`, `1:1`).
2. Run the bundled automated verifier on the **actual exported MP4(s)**:
   ```bash
   python scripts/verify_video.py out/final.mp4 --out-dir out/qc --target-lufs -14 --bake-poster
   ```
   This inspects resolution/fps/codec/duration with `ffprobe`, measures stereo **and** mono integrated LUFS + true peak, checks frame 0, creates a timestamped contact sheet (`sheet.jpg`), detects hard-cut seam frames, picks and optionally bakes a sharp poster frame 0, and outputs `qc_report.json`.
3. Inspect `out/qc/sheet.jpg` yourself — **measurements never replace eyes**.
4. Deliver: final MP4(s), optional no-BGM stem, editable source files, `CREDITS.txt` (paste-ready licence log), `qc_report.json`, and **5 riskiest headphone-check timestamps** (honestly state that audio was measured, not heard).

---

## Bundled Files

| Path | Purpose |
|---|---|
| [references/architecture-3d-ui.md](./references/architecture-3d-ui.md) | Three.js, `gl3d.js`, Isometric 2.5D, HyperFrames & Remotion hybrid recipes + crisp 3D UI rasterization rules |
| [references/motion-and-editing.md](./references/motion-and-editing.md) | One-camera grammar, 9 causal transitions, kinetic typography, easing table, 5 intensity tiers, raw-footage editing |
| [references/ad-and-conversion.md](./references/ad-and-conversion.md) | Hook→CTA arcs, 7 tones, CSV A/B matrix, multi-aspect safe zones, AI hybrid 17-slot prompt spine |
| [references/sound-and-sync.md](./references/sound-and-sync.md) | Beat-grid sync, real SFX mapping, VO script budgets, LUFS/dBTP targets, AAC offset math, licensing |
| [references/qa-and-skill-map.md](./references/qa-and-skill-map.md) | Battle-tested aesthetic rules (R/Q/S/C/P), P0/P1/P2 review format, full directory map of installed sibling skills |
| [templates/studio-stage.html](./templates/studio-stage.html) | Self-contained runnable Three.js + crisp CanvasTexture SaaS UI showcase starter (`renderAt(t)`, `?t=`, `EVENTS`) |
| [scripts/verify_video.py](./scripts/verify_video.py) | Automated MP4 verifier (`ffprobe`, stereo+mono LUFS/TP, contact sheet, cut strips, poster bake, JSON report) |
| [scripts/csv_to_variants.py](./scripts/csv_to_variants.py) | Validates hook→CTA A/B CSV matrices and outputs per-variant `props/<id>.json` for batch renders |

## Non-Negotiable Anti-Generic Bans

Never ship a video containing:
- Cross-dissolves between worlds, flat solid backgrounds, or static frames `> 3s` without intentional hold.
- Linear easing on UI, lone opacity fades, simultaneous un-staggered entrances, or bounce/elastic wobble on serious UI.
- Tilted unreadable product UI (`> 12°` on dense screens), blurry scaled-up 3D textures, or text below `26px` UI / `56px` subtitle at 1080p.
- Emoji substituting for vector icons, glowing/glinting on every card simultaneously, unclipped sheen spilling past `border-radius`.
- Fake dashboard metrics presented as real, unmasked personal data, unverified font/audio licenses, or synthesized game-pack beep SFX.
- Blind 16:9→9:16 center crops that shove headlines or CTAs under TikTok/Reels UI overlays.
