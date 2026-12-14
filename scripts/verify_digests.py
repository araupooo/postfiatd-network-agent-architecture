#!/usr/bin/env python3
"""Verify SHA256SUMS (full 64-hex digests). Exit 1 on any mismatch."""
import hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    bad = 0
    for ln in (ROOT / "SHA256SUMS").read_text().splitlines():
        if not ln.strip():
            continue
        digest, rel = ln.split(None, 1)
        rel = rel.lstrip("*")
        actual = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
        ok = actual == digest and len(digest) == 64
        print(f"{'OK' if ok else 'MISMATCH'} {actual}  {rel}")
        bad += not ok
    primary = hashlib.sha256((ROOT / "SHA256SUMS").read_bytes()).hexdigest()
    print(f"PRIMARY_DIGEST sha256(SHA256SUMS)={primary}")
    print(f"SUMMARY mismatches={bad}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
