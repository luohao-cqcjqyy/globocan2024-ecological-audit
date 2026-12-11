#!/usr/bin/env python3
"""Verify the SHA-256 checksums recorded in MANIFEST.csv."""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    manifest = ROOT / "MANIFEST.csv"
    if not manifest.exists():
        print("MANIFEST.csv not found")
        return 1
    bad: list[str] = []
    count = 0
    with manifest.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            count += 1
            target = ROOT / row["relative_path"]
            if not target.exists():
                bad.append(f"missing: {row['relative_path']}")
                continue
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            if digest != row["sha256"] or target.stat().st_size != int(row["bytes"]):
                bad.append(f"mismatch: {row['relative_path']}")
    if bad:
        print(f"FAILED: {len(bad)} of {count} entries")
        for item in bad[:20]:
            print(item)
        return 1
    print(f"OK: {count} files verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
