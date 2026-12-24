# Hybrid 3D + Crisp UI Architecture

Synthesizes `motion-design` (`engine-3d.md`), `threejs-*`, `hyperframes` (`types/3d.md`, `types/launch.md`, `runtimes.md`), `video-shotcraft` (`aesthetic-rules.md` Q1–Q10), `isometric-animation`, and `60fps-animation`.

## 1. The Golden Split: What Goes 3D vs. Flat/Crisp

| Element | Treatment | Why |
|---|---|---|
| Product hero hardware (laptop, phone, glass monolith, pedestal) | **True 3D** (Three.js + PBR) | Real reflections, rim light, bevels, and parallax depth |
| Floating feature card stacks, exploded tech-stack layers, grids | **2.5D/3D** (Three.js / CSS Iso / `gl3d.js`) | Sells system architecture & visual momentum |
| Dense UI interaction (dashboards, typing, metrics, tables) | **Razor-sharp flat or `<= 12°` tilt** | Preserves legibility down to 360px phone width |
| World transitions / zoom-dives / orbit-swaps | **3D camera move** | Connects scenes without cross-dissolves |
| End-card logo lockup + URL / CTA | **Dead-center flat/crisp** (`0°` drift) | Maximum conversion clarity & brand precision |

## 2. Fixing Blurry 3D UI Forever (The #1 SaaS Video Failure)

Root cause (proven in `video-shotcraft` Q2): Chromium rasterizes 3D-composited layers at `1920px` layout width first, then GPU-scales them up — producing chunky, blurry text no matter what DoF setting you tweak.

**Mandatory fixes:**
1. **Page screenshots:** capture at `deviceScaleFactor: 2` (`4x` for hero zoomed-in widgets). Cross-fade a `4x` cutout over `2x` base texture across `6 frames` during a punch-in.
2. **HTML/CSS 3D zoom:** zoom using **layout-level CSS `zoom`** instead of `transform: scale(zoom)` on 3D page wrappers (re-compute camera pan `Tx = 960 / zoom - cx`).
3. **Three.js `CanvasTexture`:** supersample `2x` (`w * 2, h * 2`), set `tex.colorSpace = THREE.SRGBColorSpace`, `tex.anisotropy = renderer.capabilities.getMaxAnisotropy()`, and `LinearMipmapLinearFilter`.
4. **Never set `will-change` on containers scaled by a camera** — browsers lock a low-res bitmap and blur text on zoom.
5. **Effective pixel floor (1080p):** measure `fontSize * ancestorScale * cos(rotY)`. Keep narrative titles `>= 56px`, secondary/URL/labels `>= 32px`, zoomed UI text `>= 26px`. Delete intermediate "readable-ish" micro text or intentionally blur it as background texture.

## 3. Lighting & Material Recipe (Three.js PBR — r180+)

Follow `threejs-lighting`, `threejs-postprocessing`, and `hyperframes/types/3d.md`:

- **Three-point + Dark Studio Environment:**
  - `RoomEnvironment` (via `PMREMGenerator.fromScene`) OR equirectangular HDRI with `mapping = THREE.EquirectangularReflectionMapping`. Rotate `scene.environmentRotation` (not the hero object) to sweep specular highlights gracefully.
  - **Warm key** (`DirectionalLight`, `#fff3e2`, intensity `2.4–3.2`, `PCFShadowMap` — never deprecated `PCFSoftShadowMap`).
  - **Cool rim** (`DirectionalLight` from behind-opposite angle, `#9dc5ff`, intensity `1.2–1.8`, no shadow).
  - **Subtle fill** (`HemisphereLight`, intensity `0.4–0.65`) or `RectAreaLight` strip (`RectAreaLightUniformsLib.init()` for WebGL; `RectAreaLightTexturesLib` for WebGPU).
  - **Fake contact shadow** under every floating card/device (radial gradient `CanvasTexture` plane at `y = 0.001`, `depthWrite: false`) — crisp grounding with zero shadow-acne cost.
- **Anti-plastic PBR values:**
  - Brushed/anodized chassis: `metalness: 0.78–0.92`, `roughness: 0.38–0.48` (below `0.4` creates blown-out white streaks under low lights).
  - Glass UI card: `MeshPhysicalMaterial({ transmission: 0.18, roughness: 0.12, metalness: 0.05, clearcoat: 0.7, clearcoatRoughness: 0.18, thickness: 0.25 })`.
  - Keep `scene.environmentIntensity` at `0.45–0.75` for crisp dark-studio contrast.
- **Selective Bloom & Post-Processing:**
  - Pass order: `RenderPass → UnrealBloomPass / BokehPass → SMAAPass → OutputPass`.
  - Bloom eats detail: keep `threshold: 0.85–0.95`, `strength: 0.18–0.38`, `radius: 0.35`.
  - **NaN guard:** clamp any division/shader output (`Math.max(1e-4, v)` / `clamp(color, 0.0, 4.0)`) — a single NaN pixel turns an entire bloom frame solid black!
  - Use `THREE.Timer` (not deprecated `THREE.Clock`) or strictly override from `renderAt(t)`.

## 4. Isometric 2.5D Exploded SaaS Architecture

Best for API stacks, plugin ecosystems, workflow pipelines, and "under the hood" explainer beats (`isometric-animation`):

- **True Isometric (DOM/SVG):** `transform-style: preserve-3d;` + `transform: rotateX(60deg) rotateZ(45deg);` with `perspective: none` (no accidental perspective shrink). Ground axes land at `±30°`.
- **True 3D Isometric (Three.js):** `OrthographicCamera(-d*aspect, d*aspect, d, -d, 0.1, 100)` positioned at `(10, 10, 10)` looking at `(0, 0, 0)`.
- **Per-face shading law:** fixed light direction — **top lightest, left mid, right darkest**.
- **Explode / Assemble:** drive all layers off ONE shared `--gap` (or `gap` scalar in `renderAt(t)`). Stagger reveals bottom → top (`0.12–0.15s`), lift along Z only (never scale to fake height).

## 5. Deterministic Rendering Contract (Pick One Per Track)

| Track | Contract | Motion Blur |
|---|---|---|
| **HyperFrames** | `.clip` + `data-start` + `data-duration`, paused `window.__timelines[id]`, `hf-seek` listener for Three.js/canvas, `window.__hf.buildReady` promise for heavy setup | `data-motion-blur="on"` on root (or `-shutter="180"`) |
| **Standalone 3D (`studio-stage.html` / `gl3d.js`)** | `<canvas id="c">`, `window.renderAt(t)`, `window.TOTAL`, `window.EVENTS`, `window.ready`, `?t=<sec>` still freeze, `?scale=2` for 4K | Average `8–12` sub-frames across a `180°` shutter (`alpha = 1 / (i + 1)`) — never 5 (shows ghosting) |
| **Remotion** | Pure `useCurrentFrame()` + `useVideoConfig()`, zod schema + `defaultProps`, seeded `mulberry32(seed)` | `@remotion/motion-blur` (`<CameraMotionBlur>`) or subframe accumulation |

## 6. Phone & Device Hardware Stack

Build crisp hardware directly (never stretch low-res device mockups):
1. `12` thin bevel/frame slices along `-Z` for authentic anodized edge thickness.
2. Black glass bezel panel + `2x` supersampled screen texture (`bias: +8` for art over screen, `+400` for floating hero text).
3. Subtle dynamic island / notch + sliding specular sheen band (`sheenPos` mapped to camera yaw).
4. **Rounded-corner clipping:** EVERY sheen/sweep/glint MUST be clipped inside `border-radius` / `overflow: hidden` — light bleeding past corners screams "cheap template".

## 7. 60fps Compositor & FLIP Rules (For Live Previews & Interactive Exports)

- Animate ONLY `transform` and `opacity`.
- Replace `box-shadow` transitions with `::after` pseudo-element shadow + `opacity` tween.
- Replace `height: auto` with `grid-template-rows: 0fr -> 1fr` (or `interpolate-size: allow-keywords`).
- For container reorders/resizes, use **FLIP** (batch all `getBoundingClientRect()` reads BEFORE writes to eliminate layout thrashing).
