# QA Checklist, Aesthetic Rules & Installed Skill Map

Synthesizes `video-shotcraft/references/aesthetic-rules.md`, `hyperframes/references/review.md`, `make-the-film`, `video-delivery-specs`, and `motion-video-director`.

## 1. Battle-Tested Aesthetic Rules (Quick Audit)

| Code | Rule | Failure Signal |
|---|---|---|
| **R1** | Brand wordmark & key info hold **`>= 1.0s`** still after landing (`>= 1.5–2.5s` end card) | Text vanishes before eye settles |
| **R2** | Speed comes from **acceleration + physical metaphor** (card dealing, slot-in) + `0.5s` pause | Linear constant-speed scroll ("cheap PPT") |
| **R3** | First drafts run too fast — **hero opening arc `>= 3s`**, interactions at real human speed | Viewer squints or misses click/typing |
| **R4** | Full-screen camera beat slams **`<= 3` per film**, `>= 16` beats apart | Camera shakes on every kick drum |
| **Q1** | Replicating existing UI = **real screenshots**; hand-built UI only for abstract/non-replica beats; zero PII | Fake invented dashboard passed off as real |
| **Q2** | 3D UI textures rasterized at **`2x–4x` native size**; scale via CSS `zoom`, not `transform: scale` | Pixelated / fuzzy text in 3D shots |
| **Q3** | **No handheld shake** on bright SaaS UI videos | Accidental micro-jitter |
| **Q4** | Max **1 sheen/glint per hero shot**, clipped cleanly inside `border-radius` | Every card flashes; light bleeds outside corners |
| **Q5** | Opening shot = **one hero subject**, one complete arc (focus → rise → sheen → settle) | Busy cluttered opener with 5 competing widgets |
| **Q6** | Camera angle serves legibility: **front-on for lists/tables**, slight horizontal side-angle for card closeups | Extreme tilt makes copy unreadable |
| **Q7** | Object closeup 4-pack: side tilt + visible thickness/height + orbit + contrasting dark brushed surface | Flat paper-thin mockup floating on grey |
| **Q8** | Multi-feature ending = **release-event family photo** (representative icons/widgets fly in around logo) | Weak fade-to-logo outro |
| **Q9** | Flying UI elements **seat into real layout slots** (extend scroll/grid) | Elements stay floating awkwardly above page |
| **Q10** | Document/report mockups look **publication-grade** (sidebars, comments, realistic density) | Empty box + lorem ipsum |
| **Q11** | Effective pixel height at 1080p: **subtitles `>= 56px`**, secondary/URL `>= 32px`, zoomed UI `>= 26px` | Unreadable tiny text on 360px phone screen |
| **S1–S5** | Real cinematic SFX (no game beeps), declarative cue table, re-time on every edit, foley trimmed to action, AAC offset compensated | Robotic repeating pops, late impacts, gamey bloop |
| **C1–C3** | Rewrite copy to match locked picture; concrete feature+benefit (no empty metaphors); 3D callouts live in page-space with matching perspective | Generic slogan, mismatched caption |
| **P1–P4** | Self-inspect rendered frames FIRST; decompose reference videos shot-by-shot; clean revert on wrong edit target; one animation gimmick = hero **once only** | Delivering unverified renders; repetitive shots |

## 2. Harsh-Director Visual Review Pass (Mandatory Before Final Delivery)

Generate and **actually open**:
1. Timestamped contact sheet across the whole video (`out/qc/sheet.jpg`).
2. Cut-seam strips around every hard cut / morph (`t - 0.2s`, `t`, `t + 0.2s`).
3. First frame (`t = 0`), hero reveal, fastest motion frame, last frame.
4. Phone-width check (`360px` wide resize).

Log every issue as ONE crisp line:
```text
t=4.2s · scene/selector · what a stranger misreads → exact fix · what stays untouched
```

- **P0 (Blocker):** blurry 3D text, unreadable font, empty/black frame 0, clipped logo/CTA, NaN bloom blackout, wrong UI data, PII leak, platform UI overlap in 9:16, audio clipping/missing.
- **P1 (Major):** dead stretch `> 3s`, repeated hero gimmick, cross-dissolve between worlds, abrupt camera reversal, rushed hold, uncompensated sound lag `> 2f`.
- **P2 (Polish):** tighter stagger, stronger WCAG contrast (`>= 4.5:1`), cleaner sheen clipping, subtle grain tuning.

Fix **every P0** + worthwhile P1s, re-render changed range, re-verify frames. **Never score a film out of 10.**

## 3. Delivery Package Format

```text
out/
  final-16x9.mp4           # Master (with BGM)
  final-16x9-nobgm.mp4     # Optional SFX+VO stem (when BGM is used)
  final-9x16.mp4           # Re-laid-out vertical (if requested)
  final-4x5.mp4            # Feed cutdown (if requested)
  poster.jpg               # Best sharp frame (also baked as frame 0)
  CREDITS.txt              # Paste-ready licence log for fonts, SFX, music, stock
  qc/
    qc_report.json         # ffprobe + stereo/mono LUFS/TP + cut detections
    sheet.jpg              # Timestamped contact sheet of final render
    cut_*.jpg              # Seam strips
```

In your final message, state honestly:
- What you **measured** (`ffprobe`, LUFS, true peak, frame 0, cut times).
- What you **visually inspected** (exact sheets/stills).
- What you **could not verify** (e.g. *audio was measured, not heard — check these 5 timestamps with headphones*).

## 4. Complete Map of Installed Sibling Skills Combined Here

Reach directly into these local skills under `~/.gemini/config/skills/` whenever you need a deep specialist script, template, or recipe:

| Capability | Installed Skill | Key Local Assets / Scripts |
|---|---|---|
| HTML-to-video + Studio preview | `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` | `npx hyperframes`, 450+ blocks, `hf-seek`, `media-treatment`, `check`/`snapshot` |
| Standalone WebGL2 UI-in-3D + 4K | `motion-design` | `scripts/gl3d.js`, `scripts/render.mjs`, `scripts/contact_sheet.py`, `scripts/mix.py`, `scripts/synth_sfx.py`, `templates/template-3d.html` |
| Remotion + 124 SaaS shot cards | `video-shotcraft` | `demos/`, `assets/lib/` (`PageCam`, `ClipCard`, `DigitRoll`, `VerticalTicker`), `workbench/`, `jianying-export/` |
| Full Remotion motion craft | `remotion-motion-graphics`, `remotion-video` | `references/motion-patterns.md`, `references/design-rules.md`, `assets/theme.ts` |
| Three.js PBR / Lighting / FX | `threejs-lighting`, `threejs-postprocessing`, `threejs-materials`, `threejs-shaders`, `threejs-geometry`, `threejs-asset-pipeline`, `threejs-performance` | r186 WebGL & WebGPU/TSL snippets, `RoomEnvironment`, `EffectComposer`, glTF compression |
| Isometric 2.5D exploded stacks | `isometric-animation` | CSS 3D `±30°`, SVG polygons, Three.js `OrthographicCamera` |
| 60fps compositor & FLIP | `60fps-animation`, `gsap-timeline`, `gsap-performance`, `gsap-utils` | Transform-only rules, FLIP helper, timeline labels |
| URL auto-recording w/ 3D cam | `cap-demo` *(macOS only for record; editorial rules universal)* | 12s max, click/scroll stories, beat-aligned cuts |
| Talking-head morphing B-roll | `motion-broll` | Continuous one-shape morph engine, word-synced cutaways |
| Product launch & brag films | `launch-video`, `brag`, `brag-slim` | Drop-synced reveal, 7 tone presets, poster frame 0 bake |
| Batch CSV A/B video ads | `ad-creative-video` | One-variable matrix, hook→CTA message match, multi-aspect batch CLI |
| AI ad / commercial prompt spine | `ad-director`, `commercial-pipeline`, `3d-animation`, `product-visuals` | 17-slot locked spine, canonical sheets, Recreate/Recompose rules, `edge-tts` narration |
| Logo intros & stingers | `logo-animation` | Stroke draw-on, mask wipe, build-on, sound-logo sync |
| Real-recording sound engineering | `real-sound`, `sound-effects` | Bundled CC0 kit (`sfx/kit/`), `sound_pass.py`, `arrange.py`, `mix.py`, `master.py`, `qa.py`, `audit.py`, `credits.py` |
| Voiceover & local audio | `voicestudio`, `motion-video-director` | ElevenLabs v3/v4 scripting, Demucs stem split, faster-whisper timing |
| FFmpeg & delivery specs | `ffmpeg-usage`, `video-delivery-specs` | Presets, platform bitrates, safe zones, handover checklist |
| End-to-end film mindset | `make-the-film` | Workprint-first loop, proofing biggest doubts, final measurement + eye check |
