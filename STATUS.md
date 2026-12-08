# STATUS — daily-solana-research-formula-v1

## V1 (angle: two-source confirm + 6h quarantine)
- Entry text: 582 chars / 585 bytes UTF-8 (gate 1-600). sha256 afc9ecf05249971411772f81eb7b866daf446c9542819a1b3821d542ce73c3eb
- Local per-dimension scores (documentation, not a gate):
  - C1 ordered-steps formula: 5/5 (numbered 1-5, explicit order)
  - C2 named sources/tools + contribution: 5/5 (Jupiter quotes, Birdeye price/volume, Helius webhooks/deploys, Dexscreener trends, Telegram routing)
  - C3 daily loop in order: 5/5 (06:00 UTC, checks, triggers 2x/+5%/<10%, after: quarantine recheck / alert)
  - C4 alerting: 5/5 (what, thresholds, Telegram routing, 1/mint/day + quarantine suppression)
  - C5 real-world: 5/5 (429 backoff 60s x3 + page, missing feed last-good + flag, quiet Sunday x1.5)
  - Specificity/mechanism: 5/5 (6h quarantine on feed disagreement)
  - Format compliance: 5/5 (582/600 chars, UTF-8, non-whitespace)
- Determinism: 2x runs byte-identical. Local check: PASS.
- Repo: karmilanerila/daily-solana-research-formula-v1 — commit 3ae1e507815ac26faf34221bd0a4654d70147e21, pushed HEAD:main, About verified.
- Submit: PENDING (parent re-bundle + submit).
