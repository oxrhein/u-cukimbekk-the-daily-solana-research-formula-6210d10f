# The Daily Solana Research Formula

A production-ready daily research loop for a Solana desk: named data sources
(Birdeye, Jupiter, Helius, Solscan, DexScreener), concrete trigger thresholds,
Telegram alerting with dedup, and a fail-loud policy for missing data — all in
one 574-character formula that a research desk can run with minimal rework.

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/oxrhein/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/oxrhein/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Writes the formula (574 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
Standard library only, no dependencies.
