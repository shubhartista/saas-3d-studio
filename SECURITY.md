# Security Policy

## Reporting a Vulnerability

If you discover a security issue in any script (`scripts/render_video.mjs`, `scripts/verify_video.py`, `scripts/csv_to_variants.py`) or template, **please do not open a public issue with exploit details**.

Instead, use GitHub's private **Security Advisories** tab on this repository (`Security → Advisories → Report a vulnerability`).

## Scope

- Command injection or unsafe file handling in local CLI scripts
- Unsafe HTML/JS handling in `templates/` or `examples/`
- Dependency or workflow vulnerabilities in `.github/workflows/`

Fixes are prioritized and released on `main` as soon as verified.
