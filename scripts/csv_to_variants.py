#!/usr/bin/env python3
"""
csv_to_variants.py — Convert a performance ad CSV into validated props JSON files.

Enforces two ad-testing rules from saas-3d-studio:
  1. Every row has id, hook, benefit, proof, cta (no empty message-match pairs).
  2. Optional --check-single-var <col> asserts that ONLY that column (plus id)
     varies across rows, preventing confounded A/B tests.

Usage:
  python csv_to_variants.py variants.csv props/ --check-single-var hook
"""

import argparse
import csv
import json
import sys
from pathlib import Path

REQUIRED = ("id", "hook", "benefit", "proof", "cta")


def main():
    ap = argparse.ArgumentParser(description="Validate A/B ad CSV and emit props/<id>.json files.")
    ap.add_argument("csv_path", help="Path to variants CSV")
    ap.add_argument("out_dir", help="Output directory for props JSON files")
    ap.add_argument("--check-single-var", default=None, help="Column expected to be the ONLY varying test field")
    args = ap.parse_args()

    csv_path = Path(args.csv_path).resolve()
    if not csv_path.exists():
        sys.exit(f"ERROR: CSV not found: {csv_path}")

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit("ERROR: CSV has no header row.")
        missing = [c for c in REQUIRED if c not in reader.fieldnames]
        if missing:
            sys.exit(f"ERROR: CSV missing required column(s): {missing}")
        rows = list(reader)

    if not rows:
        sys.exit("ERROR: CSV has no data rows.")

    seen_ids = set()
    for i, row in enumerate(rows, start=2):
        rid = (row.get("id") or "").strip()
        if not rid:
            sys.exit(f"ERROR: Row {i} has empty 'id'.")
        if rid in seen_ids:
            sys.exit(f"ERROR: Duplicate id '{rid}' on row {i}.")
        seen_ids.add(rid)
        for col in REQUIRED:
            if not (row.get(col) or "").strip():
                sys.exit(f"ERROR: Row {i} ('{rid}') has empty required field '{col}'.")

    if args.check_single_var:
        target = args.check_single_var
        if target not in rows[0]:
            sys.exit(f"ERROR: --check-single-var column '{target}' not in CSV.")
        varying = []
        for col in reader.fieldnames:
            if col in ("id", target):
                continue
            vals = { (r.get(col) or "").strip() for r in rows }
            if len(vals) > 1:
                varying.append((col, len(vals)))
        if varying:
            sys.exit(
                f"ERROR: Confounded A/B test! Expected only '{target}' to vary, "
                f"but these columns also vary: {varying}"
            )

    written = []
    for row in rows:
        clean = {k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
        p = out_dir / f"{clean['id']}.json"
        p.write_text(json.dumps(clean, indent=2), encoding="utf-8")
        written.append(p)

    print(f"OK: Generated {len(written)} variant prop file(s) in {out_dir}")
    for p in written:
        print(f"  - {p.name}")


if __name__ == "__main__":
    main()
