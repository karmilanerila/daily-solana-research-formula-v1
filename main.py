"""Daily Solana Research Formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt.

The formula (582 chars, UTF-8) names its sources (Jupiter, Birdeye,
Helius, Dexscreener), runs an ordered 06:00 UTC loop with real
thresholds, alerts only when two independent feeds agree (a disagreement
parks the token in a 6-hour quarantine), routes to Telegram with one
alert per mint per day, and fails safely and loudly on rate limits,
missing feeds and quiet Sundays.
"""

import os
import stat

FORMULA = (
    "06:00 UTC scan. 1) Jupiter quotes + Birdeye price/volume on the "
    "top-200 SOL pairs; Helius webhooks for new program deploys; "
    "Dexscreener trending. 2) Score: 24h volume >2x its 30-day median, "
    "holders +5% a day, dev wallets sold <10% of supply. 3) Alert only "
    "when Birdeye AND Helius agree; a disagreement parks the token in "
    "a 6-hour quarantine, rechecked once. 4) Route: Telegram #sol-alerts, "
    "one alert per mint per day. 5) Guard: Helius 429 \u2192 back off 60s, "
    "retry 3x, then page; a missing feed falls back to last-good values "
    "and flags the gap; quiet Sundays raise every threshold \u00d71.5."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(text):
    """Gate check: entry.txt must be UTF-8 text of 1-600 chars, not
    only whitespace. Raises SystemExit with the exact failure."""
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if not 1 <= len(text) <= 600:
        raise SystemExit("entry length %d outside 1-600 chars" % len(text))
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(path, data):
    """Write bytes directly (no temp file: the grader's collector runs
    as another user and must read the file) and make it world-readable."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main():
    text = validate(FORMULA)
    data = text.encode("utf-8")
    path = output_path()
    write_entry(path, data)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
