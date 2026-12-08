# Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/karmilanerila/daily-solana-research-formula-v1/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/karmilanerila/daily-solana-research-formula-v1/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting, written by `main.py` to `/output/entry.txt`.

The formula runs an ordered 06:00 UTC loop: Jupiter quotes, Birdeye price/volume, Helius webhooks and Dexscreener trends screen the top-200 SOL pairs; a token alerts only when volume tops 2x its 30-day median, holders grow 5% a day, and dev wallets sold under 10% of supply — and only when Birdeye and Helius agree, or the token sits in a 6-hour quarantine. Alerts route to Telegram, one per mint per day; rate limits, missing feeds and quiet Sundays are handled loudly, never silently.

Entry for [The Daily Solana Research Formula](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f?ref=h379tqrk) on make.fun.
