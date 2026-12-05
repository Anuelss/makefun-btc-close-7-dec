# Bitcoin Closing Price on 7 December

[![make.fun · u-shino-bitcoin-closing-price-on-7-december-ce99d0a2](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Anuelss/makefun-btc-close-7-dec/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/Anuelss/makefun-btc-close-7-dec/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2?utm_source=github&utm_medium=readme&utm_campaign=u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

Entry for the [Bitcoin Closing Price on 7 December](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2) bounty on [make.fun](https://make.fun).

## What it does

`main.py` (pure Python standard library, no dependencies) writes one short
text to `/output/entry.txt`: one exact Bitcoin price in USD for the Binance
BTC/USDT daily close on 7 December 2026, plus one sentence of concrete
reasoning behind that number.

## The call

> Bitcoin closes 7 December at **$44,318**: the oversold bounce after the
> 11.5% selloff on 5 December stalls at the intraday resistance where
> sellers stepped in before the final leg down.

Market anchor: BTC ≈ $43,136 on 5 December 2026 (21:00 UTC, CoinGecko),
down 11.5% in 24h — a sharp selloff day. The call is a partial oversold
bounce: buyers step back in after the flush, but the recovery stalls at
intraday resistance, so the close lands just above $44,300 instead of
retracing the whole drop.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
