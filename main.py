#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December -- make.fun entry.

Writes one short text to /output/entry.txt holding exactly two things:
one exact Bitcoin price in USD for the Binance BTC/USDT daily close on
7 December 2026, and one sentence of concrete reasoning behind it.

Market anchor (verified 2026-12-05 21:00 UTC via CoinGecko):
BTC ~$43,136, down 11.5% in 24h -- a sharp selloff day. The call is a
partial oversold bounce: buyers step back in after the flush, but the
recovery stalls at the intraday resistance where sellers stepped in
before the selloff's final leg down, so the close lands just above
$44,300 instead of retracing the whole drop.
"""

import os

ENTRY = (
    "Bitcoin closes 7 December at $44,318: the oversold bounce after "
    "the 11.5% selloff on 5 December stalls at the intraday resistance "
    "where sellers stepped in before the final leg down."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 240):
        raise SystemExit(f"entry length {len(text)} outside 1-240 chars")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and verify what actually landed on disk: the gate checks
    # the file, not this program's intent, so confirm byte-for-byte.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != text + "\n":
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    if "$44,318" not in on_disk or on_disk.count("$") != 1:
        raise SystemExit("read-back check: entry must hold exactly one price")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
