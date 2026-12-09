#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one price call for ETH for the next trading day to
<output>/entry.txt. The call is fixed at build time from live market
levels fetched 2026-12-09 ~07:16 WIB (CoinGecko: ETH $1,432.99,
-0.82% 24h; BTC $47,427, -0.10% 24h), after ETH's -20% crash of
Dec 2-6 and a partial bounce to ~$1,443 on Dec 8.

The call fades that relief bounce: the crowded field will mostly call
a bounce continuation, so this entry takes the other side with a
distinct, checkable driver (net outflows from US spot ETH ETFs on the
day, verifiable the next morning) and one exact invalidation price.
The text names only ONE exact ETH price ($1,478) so the invalidation
cannot be read as a range or an approximation.

Python 3.13 standard library only. Deterministic: same output every run.
"""

import os
import sys

ENTRY = (
    "ETH falls tomorrow: spot ETH ETFs log net outflows as the "
    "post-crash bounce fades. This call is wrong if ETH trades at $1,478."
)

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    sentences = [s for s in text.split(".") if s.strip()]
    if not (1 <= len(sentences) <= 2):
        print(f"entry has {len(sentences)} sentences, need 1-2",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Post-write re-read guard: what the grader reads must be exactly
    # what we wrote, valid UTF-8, within the length and sentence bounds.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("re-read mismatch", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(back) <= MAX_CHARS):
        print("re-read length out of bounds", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(back)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
