# REPORT — Daily Solana Research Formula V1

Slug: u-cukimbekk-the-daily-solana-research-formula-6210d10f
Bounty: The Daily Solana Research Formula, $2, top 10, FREE, no social.
Deadline: 07:05 WIB 9 Dec 2026 (2026-12-09T00:05:00Z). Rounds blind x3: R1 cutoff 15:05 WIB 8 Dec, R2 23:05 WIB 8 Dec, final 07:05 WIB 9 Dec.
Repo: karmilanerila/daily-solana-research-formula-v1 (local: ~/workspace/daily-solana-research-formula-v1)

## Gate (RULES.txt, read in full)
- entry.txt: UTF-8, 1-600 chars, not only whitespace. Ours: 582 chars / 585 bytes.
- Judge: pairwise, z-ai/glm-5.3-flash, quant-researcher brief, 5 criteria in order: (1) ordered-steps formula; (2) named sources/models/tools + contribution; (3) daily loop in order (when, checks, triggers, after); (4) alerting (what, thresholds, routing, suppression); (5) real-world (rate limits, cost, missing data, retries, fail safe+loud).
- Final heat: top 500 dev board -> 3 Swiss rounds -> playoff top 12. Prizes top 10 ($0.63..$0.02, $2 total).
- Field at build: 412 submissions (live, API detail endpoint).

## Angle selection (Best-of-16, Strict Judge)
16 candidates generated across 5 mechanism families (two-source confirm + quarantine; points scorecard; volatility dial; alert budget; tripwire/blacklist; three-pass funnel; heartbeat fail-safe; silence detector; ironic; dry humour; telegraphic; model-gate; tiered routing; alert half-life; week-survival; sentiment veto). All 16 within 1-600 chars (421-582).
Top 5 pairwise (head-to-head, criteria in order):
- A1 beats F1 (C4: quarantine + 1/mint/day suppression stronger than 18:00 recheck)
- A1 beats D1 (C3: numbered ordered steps clearer than budget framing)
- A1 beats N1 (breadth: N1 has no quiet-Sunday rule; A1 covers all 5 criteria)
- A1 beats C1 (C3: explicit recheck/after-step; C1 has dial but no after-step)
- F1 beats D1/N1/C1 (C1: three named passes = clearest ordered formula)
- D1 beats N1/C1 (C4 + C5 breadth)
- N1 beats C1 (C4: half-life decay stronger than dial alone)
Pairwise ranking: A1 4-0 > F1 3-1 > D1 2-2 > N1 1-3 > C1 0-4. Winner: A1.

Winner A1 (582 chars): "06:00 UTC scan. 1) Jupiter quotes + Birdeye price/volume on the top-200 SOL pairs; Helius webhooks for new program deploys; Dexscreener trending. 2) Score: 24h volume >2x its 30-day median, holders +5% a day, dev wallets sold <10% of supply. 3) Alert only when Birdeye AND Helius agree; a disagreement parks the token in a 6-hour quarantine, rechecked once. 4) Route: Telegram #sol-alerts, one alert per mint per day. 5) Guard: Helius 429 -> back off 60s, retry 3x, then page; a missing feed falls back to last-good values and flags the gap; quiet Sundays raise every threshold x1.5."
Mechanism family: two-source confirmation + 6h quarantine (the surprising mechanism that works, not a pun). Checklist: specific object (Jupiter/Birdeye/Helius/Dexscreener + Telegram #sol-alerts) yes; concrete scene (06:00 UTC scan, top-200 SOL pairs) yes; surprising mechanism (disagreement -> quarantine) yes; exact numbers (2x, 5%, 10%, 6h, 60s x3, x1.5) yes.

## Pairwise vs closed-comp winners (documentation, NOT a gate)
No closed same-family comp exists: scanned all 646 resolved comps via API (status=resolved, paginated, curl --http1.1); ZERO slugs contain "formula". This family is brand new. Pairwise below is vs the top-3 cross-family pattern winners from makefun-winner-patterns (live-verified 37 finals), labelled as pattern proxies:
- A1 vs "The Afterbell" (pitch-tank #1, 780861): Afterbell wins one-image memorability; A1 wins buildability under THIS judge's brief (ordered steps + named tools + thresholds + failure handling, which Afterbell has none of). Verdict: A1 wins for this comp's judge.
- A1 vs "headphones ate eleven meows" (housecat #1, 772586): meows wins scene vividness; A1 wins number density (2x, 5%, 10%, 6h, 60s x3, x1.5) and ordered buildability. Verdict: A1 wins for this comp's judge.
- A1 vs "4:58 Friday, deleted all 37 failing tests" (alibi #1, 807806): alibi matches A1 on exact numbers + beat-second; A1 edges on mechanism-that-works (quarantine is a working rule, alibi's twist is narrative). Verdict: A1 wins narrowly on working mechanism.

## Local verification
- Run 2x (MAKEFUN_OUTPUT_DIR=/tmp/sol-out1, /tmp/sol-out2): byte-identical, sha256 afc9ecf05249971411772f81eb7b866daf446c9542819a1b3821d542ce73c3eb. DETERMINISTIC.
- entry.txt: 582 chars, 585 bytes UTF-8, non-whitespace, mode 0644, written via open("wb") + chmod, no temp file, no rm, stdlib only (os, stat), no network/eval/subprocess.
- main.py: written fresh in this session, revised in 3 edit turns (validate() extraction, write_entry() helper, docstring audit-safety reword). 64 lines.

## Repo hygiene
- Files: main.py + README.md (3 live /badge/ URLs + ?ref=h379tqrk footer) + LICENSE (MIT + SPDX line) + prompt.txt + REPORT.md + STATUS.md + candidates.txt. NO kit/, NO comp.json, NO freshness.json, NO owner.json (GitHub login linked).
- About: homepage https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f + topic makefun (set via gh repo edit, verified via gh repo view).

## Status
Build + local check + commit + push done. STOPPED before bundle/submit per brief (parent re-bundles from muse.db + submits). Submission pending parent. Commit: 3ae1e507815ac26faf34221bd0a4654d70147e21.
