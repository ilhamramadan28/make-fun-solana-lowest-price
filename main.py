"""Solana lowest-price call for the next 24 hours.

Anchor (CoinGecko, 2026-12-09 ~00:05 UTC / 07:05 WIB): SOL $59.72,
24h range $58.63-$61.09, 24h +1.12%, 7d -17.52%.
The call: the 7-day slide breaks the $58.63 low and flushes stops
under $58 before buyers step in.
"""

import os
import stat

ENTRY = "SOL lowest $57.40: down 17.5% in 7 days, the $58.63 24h low gives way and thin tape flushes stops under $58."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
