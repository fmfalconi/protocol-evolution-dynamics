#!/usr/bin/env python3
"""Draw the PED random-sample retrodiction battery from the frozen frame.

Usage:  python3 draw.py <bitcoin_block_hash_hex>

The seed is the hash of the first Bitcoin block whose header timestamp is at or
after 00:00:00 UTC on R+1, the day after the release date R (METHODOLOGY §8.13),
so the draw cannot be known or steered when the frame is frozen. Anyone can rerun this script with that
block hash and obtain the identical result.

Method (version-independent; no use of Python's random module): every eligible
row is keyed by SHA-256(block_hash_hex_lowercase + ":" + rank); rows are sorted
by key. The first 10 are the battery; the remainder, in order, is the reserve
sequence used only under the replacement rule in SAMPLING-FRAME.md.
"""
import csv
import hashlib
import os
import sys

BATTERY_SIZE = 10
FRAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frame.csv")
FRAME_SHA256 = "3f200734053bedae54b7d07176a327df0ee2b1a04bc532e0db02df95b2e69d4f"


def main() -> int:
    if len(sys.argv) != 2 or len(sys.argv[1]) != 64:
        sys.stderr.write("usage: draw.py <64-hex-char bitcoin block hash>\n")
        return 2
    seed = sys.argv[1].lower()
    int(seed, 16)  # raises if not hex
    with open(FRAME, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != FRAME_SHA256:
        sys.stderr.write(f"REFUSED: frame.csv hash {digest} does not match the frozen frame.\n")
        return 2
    with open(FRAME, newline="") as f:
        eligible = [r for r in csv.DictReader(f) if r["status"] == "eligible"]
    keyed = sorted(eligible, key=lambda r: hashlib.sha256(f"{seed}:{r['rank']}".encode()).hexdigest())
    print(f"seed block hash: {seed}")
    print(f"frame sha256:    {digest}  ({len(eligible)} eligible rows)\n")
    print("BATTERY")
    for i, r in enumerate(keyed[:BATTERY_SIZE], 1):
        print(f"  {i:2d}. rank {r['rank']:>3}  {r['name']}")
    print("\nRESERVE SEQUENCE (replacement rule only)")
    for i, r in enumerate(keyed[BATTERY_SIZE:], 1):
        print(f"  R{i:<3d} rank {r['rank']:>3}  {r['name']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
