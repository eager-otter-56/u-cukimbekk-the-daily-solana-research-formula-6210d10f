[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun · rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/eager-otter-56/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun · reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/eager-otter-56/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

A practical AI workflow formula for automating daily Solana market research and alerting: named sources (Pyth, Birdeye, Helius, Jupiter, Dune), an ordered 06:00 UTC loop, real thresholds, Telegram/Slack routing with hash dedup, and per-feed fallbacks that fail loudly. Run `python3 main.py`; it writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Entry

> 06:00 UTC, SOL gapped overnight: 1) Ingest Pyth (price), Birdeye (volume/liquidity), Helius webhooks (whale transfers), Jupiter (DEX depth). 2) Flag SOL >5% in 24h, volume >2x 7d avg, liquidity <$1M, or one wallet net-buying >$250k. 3) Verify on Dune (holders); keep only signals confirmed by 2+ sources. Operator then gets critical alerts to Telegram, 08:00 digest to Slack #research; dedup by token+signal hash, 6h cooldown, max 3/token/day. On 429/outage retry 3x backoff, fall back Pyth to Birdeye, Helius to SolanaFM, post gap in Slack - so no silent miss reaches the desk.
