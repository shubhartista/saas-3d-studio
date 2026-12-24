# Contributing to `saas-3d-studio`

Thank you for helping grow **`saas-3d-studio`** into an open, deterministic 3D + crisp UI video toolkit for developers and indie builders!

## Ways to Contribute

| Area | Good First Contributions |
|---|---|
| **Templates (`templates/`)** | Vertical `9:16`, feed `4:5`, square `1:1`, terminal typing, pricing card, mobile phone frame, or isometric stack themes |
| **Examples (`examples/`)** | Complete worked examples for real or fictional SaaS/OSS products (SPEC, CSV, HTML stage, QC sheet, CC0 SFX credits) |
| **Scripts (`scripts/`)** | Cross-platform improvements (`windows`, `macos`, `linux`), tests, beat-grid helpers, or preflight checks |
| **Docs (`references/`, `HOW_TO_USE.md`)** | Better recipes, troubleshooting fixes, or clearer agent setup guides |

## Ground Rules

1. **Deterministic only:** Every template must be a pure function of `t` (`window.renderAt(t)` and `hf-seek`), use seeded PRNG (no unseeded `Math.random()` / `Date.now()` / timers), and support `?t=<sec>` freeze frames.
2. **Crisp UI quality:** Supersample 3D `CanvasTexture` UI at `2×`+, keep effective text legible on mobile (`>= 26px` UI / `>= 56px` captions at `1080p`), and avoid cross-dissolves or flat backgrounds.
3. **Licensed assets only:** Only submit **CC0 / Public Domain / MIT** assets or original code — never copyrighted music, unverified fonts, or real customer PII.
4. **No spam or trivial PRs:** Make each pull request solve a real problem or add meaningful value.

## Local Testing Before Opening a PR

All CI checks run automatically on every PR. Run them locally first:

```bash
# 1. Check JS syntax
node --check scripts/render_video.mjs

# 2. Check Python syntax
python -m py_compile scripts/verify_video.py scripts/csv_to_variants.py

# 3. Validate A/B CSV script on the bundled example
python scripts/csv_to_variants.py examples/acme-flow/variants.csv /tmp/props_test --check-single-var hook

# 4. Run verify_video.py on the bundled 1080p demo (or a synthetic ffmpeg clip)
python scripts/verify_video.py examples/acme-flow/demo-16x9.mp4 --out-dir /tmp/qc_test --target-lufs -20
```

## Pull Request Checklist

- [ ] One focused change per PR (clear title & brief description)
- [ ] All checks above pass locally
- [ ] For new templates or visual changes: include a screenshot or short preview clip
- [ ] Zero personal paths, secrets, or unverified third-party media committed
- [ ] Every third-party SFX/font/asset is properly credited and OSI/CC0 licensed
