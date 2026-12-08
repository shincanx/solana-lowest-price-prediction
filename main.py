"""Solana lowest-price prediction for the next 24 hours.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the predicted lowest
SOL price in USD for the next 24 hours, plus a few words of reasoning.

Forecast basis (researched 8 Dec 2026, ~21:10 WIB, before the 9 Dec 21:10
WIB deadline):
  - SOL spot ~$59.84-60.10, 24h range $58.68-62.23 (24h low $58.72)
  - Dec 7 low $58.94, Dec 6 low $56.49, Dec 5 flush low $53.02
  - 7-day slide about -17% to -18.6%, 1-month about -30.8%
  - Technicals flagged Strong Sell; the selloff is driven by a crypto
    security scare, so momentum favours one more leg down rather than a
    bounce. The call breaks the Dec 5 flush low by a hair: bold enough
    to stand out from the $53-58 cluster of rival calls, close enough
    to a real level to stay checkable.
"""

import os

PREDICTED_LOW_USD = 52.74
PRIOR_FLUSH_LOW_USD = 53.02  # Dec 5 low
WEEKLY_SLIDE_PCT = 17

LINE = (
    f"SOL lowest ${PREDICTED_LOW_USD:.2f} \u2014 breaks the Dec 5 flush low "
    f"${PRIOR_FLUSH_LOW_USD:.2f} as the -{WEEKLY_SLIDE_PCT}% weekly slide and "
    "strong-sell momentum extend the flush."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
