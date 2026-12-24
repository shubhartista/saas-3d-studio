# Motion Grammar, Transitions & Editing Craft

Synthesizes `motion-design` (`style-rules.md`), `hyperframes` (`motion.md`), `motion-broll`, `logo-animation`, `launch-video`, `remotion-motion-graphics`, and `motion-video-director`.

## 1. Editing Intensity Matrix (Pick One Per Project)

| Level | Video Type | Avg Shot | Do | Avoid |
|---|---|---|---|---|
| **1 — Restrained** | Enterprise B2B / Finance / Health | 3–6s | Slow push-ins, clean lower thirds, generous whitespace, calm fades | Glitch, hard flashes, shaky cam |
| **2 — Clarity-First** | SaaS Explainer / Product Walkthrough | 2.5–5s | Crisp UI animation, focus zooms, causal cursor, smooth morphs, subtle real SFX | Shaky cam, neon gimmicks, stacked effects |
| **3 — Launch Balanced** *(default)* | Product Showcase / Launch Film | 1.5–3.5s | 3D hero reveal, shape morphs, drop-synced reveal, kinetic callouts, real foley | Dead stretches `> 3s`, repeated hero gimmicks |
| **4 — High Energy** | Paid Social Ads / UGC / Shorts | 0.8–2.2s | Fast hook (`< 1.7s`), burned-in kinetic captions, punch zooms, sharp beat cuts | Slow logo intros, tiny text |
| **5 — Hyper** | Sizzle Reel / Teaser / Editing Showcase | 0.4–1.5s | Extruded 3D type, whip transitions, light-streak dives, SFX on nearly every beat | Static frames `> 1.5s`, dead air |

## 2. One-Camera Continuity Rules

1. **Fast-in, long-tail settle:** opening pull-back / hero arrival uses exponential ease-out (`expo.out` / `power4.out`). First drafts are almost always too fast — slow cramped beats by `~30–50%`.
2. **Never reverse direction mid-move:** no push-in then pull-out on the same subject; no orbit that stops and turns back. Drive each macro arc with one continuous curve.
3. **One hero focal point per moment:** place the subject on an invisible center crosshair during hooks, hero reveals, and end cards. Keep the next focal point near the previous one to guide eye-trace.
4. **No idle handheld shake on bright SaaS UI:** camera jitter makes UI look broken. Reserve micro-handheld (`<= 0.02`) strictly for dark documentary or live-action shots.
5. **Motion hierarchy:** keep landed titles **dead still** while the world, camera, or next UI state carries motion. Idle objects on screen `> 2s` (not titles) may gently breathe via low-amplitude sine or slow `3–5°/s` orbital drift.
6. **Card-physics metaphor:** for bulk card/row/tile cascades, use accelerating physical cadence (e.g., *dealer dealing cards* or *gravity slot-in*), ending into real layout slots (never floating permanently above the UI), followed by **`>= 0.5s` still pause**.

## 3. Nine Transitions With a Cause (Zero Cross-Dissolves!)

Use `3–5` distinct causal transitions per film; match speed & direction across the cut:

| Transition | Exact Timing & Mechanics | Best For |
|---|---|---|
| **1. Zoom through a button** | Camera tracks to button (`0.5–0.6s`, blur), button scales `8% -> 250%` (`0.35s`, `power3.in`), fill becomes next world | CTA → App reveal, Login → Dashboard |
| **2. Object becomes the world** | Pill/card gives `~8%` squash anticipation, then expands past frame (`0.65s`, `power2.inOut`, radius shrinking); flood with next BG color first, ease next scene in `93% -> 100%` | Card → Feature deep-dive |
| **3. Container morph** | One element resizes/re-corners/re-colors into the next (`110px icon -> 880px prompt box` in `0.2–0.3s` `power3.out`, horizontal blur `12 -> 0px`) | One-shape continuous walkthrough |
| **4. Carry across** | Output artifact shrinks `1 -> 0.6` (`6px` peak blur mid-move) and lands *inside* its slot in the next workspace | Widget → Integrated dashboard |
| **5. Orbit swap (edge-on)** | Camera orbits hero card; swap texture/object on the exact perpendicular frame (`phi = atan2(dir.z, dir.x)`) where the card is edge-on and invisible | Before/After, Feature A → B |
| **6. Colour flood** | Hero object stays locked while the entire background floods to next brand tone in `0.4s` `power2.inOut` | Mood shift (problem → solution) |
| **7. Whip smear** | Horizontal/vertical blur smear (`0.13–0.3s`, `15–20px` peak), arriving scene lands blurred and sharpens in `0.13s` | High-energy montage cuts |
| **8. Iris from click** | `clip-path: circle()` expands from exact cursor click coordinates over `0.15–0.3s` | Causal mode/theme switch |
| **9. Dip cut** | Outgoing frame darkens `~40%` for `3 frames` before hard cut | Intentional dramatic punctuation |

## 4. Cursor Causality & One-Shape UI Morphs (`motion-broll` + `launch.md`)

- **Cursor size:** `4%–7%` of frame width so it reads on mobile! Enter from off-screen along a gentle arc, decelerate smoothly onto the button center.
- **Click action:** cursor scales `1 -> 0.85 -> 1` (fast press `3f`, rebound `4f`). The UI state change begins **on the exact click frame**. No cheesy giant ripple rings on every click.
- **Text swapping inside a morphing container:** separate exit timing (`blur 0 -> 8px`, `opacity 1 -> 0`, `0.12s`) from enter timing (`blur 8 -> 0px`, `opacity 0 -> 1`, `0.16s`) so old and new text never overlap mid-morph.

## 5. Easing Role Table

| Role | Ease | Duration | Notes |
|---|---|---|---|
| Arrival / Entrance | `expo.out` / `power4.out` | `0.45–0.85s` | Long tail, zero sudden stop |
| Exit | `power3.in` | `40–50%` shorter than entrance | Clean single move; never slide → stop → leave |
| Camera Move / Flood | `power2.inOut` | `0.6–1.4s` | Symmetric acceleration & deceleration |
| Tactile UI Spring (premium) | Damping ratio `0.75–0.85` / `back.out(1.25)` | `0.28–0.5s` | Micro-overshoot `<= 5–8%`, never cartoon bounce |
| Playful Accent | Damping ratio `0.45–0.6` | `0.35–0.55s` | Position/size only — never bounce opacity/color |
| Progress / Orbit / Rotate | `linear` | Continuous | Only place linear is allowed |

## 6. Kinetic Typography & Logo Construction

- **System:** max `2` typefaces (+ optional mono for code/metrics). Contrast by scale & weight (`keyword = 2–4x` filler word). Tighten tracking (`-0.02em` to `-0.04em`) on display headlines. Sentence case for clean SaaS authority.
- **Rotate entrance methods across the film** (never fade-slide-up every line):
  1. Per-word blur-in (`blur(8px) -> 0`, `opacity 0 -> 1`, `y +18px -> 0`, stagger `60–90ms`).
  2. Color-fill wipe per word (muted grey → crisp ink, no movement).
  3. Slot-machine vertical word swap inside a masked line (`0.1s` per swap).
  4. Mono scramble/decode for technical taglines.
  5. Counter roll (`easeOutCubic`, ending crisp on the exact beat with a subtle tick SFX).
  6. Text-behind-subject / 3D page-space callout (serif + highlighter sweep, matching camera perspective).
- **Reading holds (non-negotiable):**
  - Short label: `>= 0.8s` settled.
  - Headline/sentence: `0.5s + 0.3s per word`.
  - Brand wordmark / End card: `>= 1.5–2.5s` dead-still hold.
- **Logo reveal (`logo-animation`):** pick **ONE** mechanical technique (`stroke draw-on` via `pathLength="1"` OR `clipPath mask wipe` OR `staggered build-on` OR `icon -> wordmark morph`). Run `0.8–2.5s`. Land the final settle `1.04 -> 1.00` **on the audio sonic accent frame**. Respect logo clearspace; keep a static end-frame fallback.

## 7. Five-Layer Scene Stack

Bottom → top on every single scene:
1. **Atmosphere / Ground:** multi-stop mesh gradient, dark brushed metal, subtle radial vignette, or 3D horizon fog (never flat `#000` or `#fff`).
2. **Hero 3D World / Assets:** real footage (`<OffthreadVideo>` in Remotion, muted `<video>` + separate `<audio>` in HyperFrames, Ken Burns `1.0 -> 1.08` on stills), hardware frames, card stacks, exploded layers.
3. **Crisp UI & Kinetic Type:** real `2x–4x` UI captures, vector SVG icons (consistent stroke weight), headlines, causal cursor.
4. **Grade & Selective FX:** restrained color grade, single clipped hero sheen (never on every card), selective bloom (`threshold >= 0.85`).
5. **Tactile Finish:** subtle organic grain (`3–6%` opacity) + gentle edge vignette.
