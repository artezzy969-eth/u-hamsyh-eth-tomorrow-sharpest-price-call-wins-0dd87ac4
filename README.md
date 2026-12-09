# ETH Tomorrow: Sharpest Price Call Wins

Free entry for the make.fun bounty
`u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4` ($2 pot, top 3 paid).

## The call

> ETH falls tomorrow: spot ETH ETFs log net outflows as the post-crash
> bounce fades. This call is wrong if ETH trades at $1,478.

One direction (down), one specific checkable catalyst (net outflows
from US spot ETH ETFs, verifiable the next morning), and one exact
invalidation price ($1,478 — above the Dec 8 recovery high of ~$1,443,
so a trade there proves the fade wrong). The text names only that one
exact ETH price, so the invalidation cannot be read as a range.

## Why this call

Built 2026-12-09 ~07:16 WIB on live CoinGecko levels: ETH $1,432.99
(-0.82% 24h), BTC $47,427 (-0.10% 24h). ETH crashed ~20% over Dec 2–6
($1,662 → $1,329) and only partly recovered to ~$1,443 by Dec 8.
The crowded field will mostly call the bounce continuing; this entry
fades the relief move with a distinct, ETF-flow angle instead.

## How to run

```sh
python3 main.py
```

Writes one text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or
`/output/entry.txt` when the variable is unset): UTF-8, 1–240 chars,
1–2 sentences. Python 3.13 standard library only; deterministic —
the same output on every run. The program enforces the length and
sentence guards itself and re-reads the file after writing to confirm
what the grader will read is exactly what was written.

## License

MIT — see `LICENSE`.
