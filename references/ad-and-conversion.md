# Ad Structure, Conversion Science & Hybrid AI Assets

Synthesizes `launch-video`, `brag`, `ad-creative-video`, `ad-director`, `commercial-pipeline`, `3d-animation`, `product-visuals`, and `video-delivery-specs`.

## 1. Runtime & Beat Arcs

Pick runtime explicitly before storyboarding — never pad a 6s bumper with setup:

| Format | Length | Arc & Proportions |
|---|---|---|
| **Bumper** | `6s` | Hook (`0–1.5s`) → Hero Product/UI (`1.5–4s`) → End Card (`4–6s`) |
| **Performance Ad** | `15s` | Hook (`0–2s`, trigger `< 1.7s`!) → Problem/Context (`2–5s`) → UI Payoff (`5–10s`) → Proof (`10–12.5s`) → Matched CTA (`12.5–15s`) |
| **Brag / Social Launch** | `15–25s` | Hook (`2–3s`) → Reveal (`2–4s`) → 2–3 sharp real-UI highlights (`6–14s`) → Punchline + End Card (`2–4s`) |
| **Flagship Launch Film** | `30s` | Hook (`0–3s`) → Tease (`3–9s`) → **Drop Reveal** (`9–13s`) → Kinetic Feature Montage (`13–24s`, `0.6–1.0s`/benefit) → Family-Photo End Card (`24–30s`, hold `>= 2s`) |
| **Explainer / Demo** | `30–60s` | Curiosity Hook → Pain/Myth → Mechanism A (Iso 3D / UI flow) → Mechanism B (Proof) → Kicker + CTA |

**Core conversion laws:**
- **Show the real thing.** Generic filler copy like *"Streamline your workflow"* is banned. Use exact product nouns, outcomes, and real UI states.
- **No silent logo intro.** Start on motion, tension, or a compelling result in **frame 0** (frame 0 doubles as the social player thumbnail!).
- **Family-photo end card** (for multi-feature SaaS): pull one representative icon/widget from each shown feature into frame from four directions around the centered brand mark, hold `>= 1.5–2s`, show one crisp URL/button CTA.

## 2. Seven Tone Presets (`brag`)

| Preset | Energy | Best For | Pacing & Type |
|---|---|---|---|
| `polished` | Serious, architectural | Flagship SaaS, AI tools, B2B | Calm confidence, high contrast, sentence case, restrained sound |
| `cinematic` | Trailer-scale, dramatic | Hardware + software, major v2 drops | Deep sub riser → drop reveal, 3D dives, dark studio lighting |
| `app-store` | Smooth, card-clean | Consumer apps, mobile launches | Light neutral ground, crisp cards, tactile pops, upbeat groove |
| `default` | Playful, postable | Indie launches, OSS projects | Fast-in holds, light wit, sharp feature highlights |
| `deadpan` | Dry, understated | Technical devs, clever tools | Minimal cuts, dry typography, restraint = humor |
| `yc-parody` | Deadpan startup satire | Viral X/LinkedIn launches | Mock-epic claims grounded in funny real details |
| `chaotic` | Fast, loud, kinetic | Meme drops, hype teasers | Rapid beat cuts, big type, punch zooms, high SFX density |

## 3. Data-Driven A/B Batch Variants (`1 template × CSV = N ads`)

Two rules that make performance testing actually work:
1. **Isolate ONE variable per variant.** Hold layout, music, motion, and timing identical; swap only `hook` (test hooks first — highest CPA impact!), then winning hook × `cta`, then `offer`/`proof`.
2. **Message-match Hook → CTA.** *"Stop losing 2 hrs in meetings"* MUST end on *"Save 2 hrs — try free"*, never generic *"Learn more"*.

**Hook Taxonomy:**
- *Problem-first:* "I didn't realize how much X was costing me until..."
- *Pattern interrupt:* "Most [category] dashboards lie to you."
- *Curiosity gap:* "Nobody talks about the one step slowing down..."
- *Immediate benefit:* "Cut [task] from 40 minutes to 3."
- *Direct callout:* "If you ship [artifact] every week, watch this."

Use the bundled generator to validate & expand CSV rows:
```bash
python scripts/csv_to_variants.py variants.csv props/ --check-single-var hook
```
Then render one representative variant across **all** target aspects and verify stills before batch-rendering the entire matrix!

## 4. Multi-Aspect Master & Safe Zones (Re-layout, Never Blind Crop!)

Build **16:9 (`1920x1080`)** as master with a **center 1:1 title-safe spine** (`x: 420..1500` in 1920px wide), then **re-layout** text/logos vertically for `9:16`.

| Platform | Ratio | Pixels | Codec / Bitrate | Danger Zones (Keep Clear!) |
|---|---|---|---|---|
| YouTube / Web Hero / X | `16:9` | `1920x1080` (4K: `3840x2160`) | H.264 `16–20 Mbps` (4K `35–45`), `+faststart` | Keep critical text inside inner `90%` |
| Instagram Reels / Shorts | `9:16` | `1080x1920` | H.264 `8–12 Mbps`, AAC `320k` `48kHz` | Top `~250px` (`13%`), bottom `~380–420px` (`20–22%`) |
| TikTok In-Feed | `9:16` | `1080x1920` | H.264 `8–12 Mbps` | Top `~220px`, bottom `~420px`, **right `~140px`** (icons!) |
| Meta Feed (optimal) | `4:5` | `1080x1350` | H.264 `8–12 Mbps` | Center `90%`; keep CTA clear of bottom `10%` |
| Square Feed | `1:1` | `1080x1080` | H.264 `8–12 Mbps` | Inner `90%` |
| Web Autoplay Loop | `16:9` | `1920x1080` or `1280x720` | Muted MP4 + WebM + poster JPG | Compress aggressively, seamless loop |
| Broadcast / Archive | `16:9` | `1920x1080` | ProRes 422 HQ, R128/A85 | Title-safe `90%`, action-safe `93%`, slate + textless |

**Captions:** ALWAYS burn open captions for Reels/TikTok/Shorts (`1–2` lines max, high contrast, `60–70%` down or above bottom UI band). Ship `.srt`/`.vtt` sidecar for YouTube/web.

## 5. Hybrid AI-Asset Slot (When Physical Product or Human Talent Is Needed)

When a SaaS/product ad mixes **AI-generated footage or lifestyle plates** with crisp 3D + UI code scenes, follow the locked rules from `ad-director`, `commercial-pipeline`, `3d-animation`, and `product-visuals`:

1. **Canonical assets BEFORE video prompts.** Build once, attach everywhere: (a) Style key, (b) Empty location plate (with subject-bleed guard: *"EMPTY LOCATION PLATE — NO people, NO hero subject"*), (c) Character sheet (`2:3` full body, neutral backdrop), (d) Hero product sheet (`1:1` isolated, verbatim label typography + scale relative to a hand in cm).
2. **End card & UI ALWAYS generated in code**, never by the video model! In every AI video prompt, keep `NO ON-SCREEN TEXT (CRITICAL)` early with zero carve-outs — exceptions reopen burned-in caption hallucinations.
3. **17-slot prompt spine** (exact order for AI live-action/product shots):
   `1 HEADER (shot count, runtime, cut policy, speed)` → `2 STYLE PREFIX (invariant capture stack, NOT 3D render/game engine)` → `3 NO ON-SCREEN TEXT` → `4 CRITICAL BLOCKS (cap 4: THE PRODUCT, THE ON-PACK TEXT, etc.)` → `5 ASSETS (@imageN = identity + THIS SCENE + 100% match)` → `6 GEOMETRY MAP (LEFT/MIDDLE/RIGHT + depth planes)` → `7 FIRST FRAME (already moving)` → `8 OPTICS (FOV deg + mm)` → `9 CAMERA (Locked-off / Gentle / Heavy / Violent handheld)` → `10 LIGHT & COLOUR` → `11 ATMOSPHERE` → `12 CAPTURE REALISM (matte specular kill, moisture)` → `13 ACTION TIMING` → `14 PHYSICS (mass, contact, rebound)` → `15 ACTING` → `16 AUDIO (diegetic only — suppress music/VO for the edit!)` → `17 LOCKS`.
4. **Always batch of 4** for AI image/video rolls, judge on objective defect checks (identity, label spelling, geometry, no bleed), never "prettiest frame".
5. **Product still placement:** use `product-visuals` **Recreate** (attach 1: scene, 2: product) to drop into an exact reference frame, or **Recompose** (attach 1: product only) to rebuild lighting around the product.
6. **Legal & Claims Check:** disclose spec ads with a subtle line, never run spec ads as paid ads, never invent testimonials/metrics/badges, strip all real customer PII from UI captures.
