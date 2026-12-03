#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short forecast (<=280 chars) to /output/entry.txt.

Forecast: Bitcoin closes Dec 6, 2026 (the day after entries close on
Dec 5, 2026) at $49,800.

Grounding (CoinGecko, 2026-12-03 ~14:30 UTC, researched at build time):
- BTC $52,796, down 11.3% in 24h on $77B volume, breaking below $55k.
- Month-long slide: $80,443 on 2026-11-05 down to $52,796 — about -34%.
- Derivation of $49,800: at half of today's -11.3% pace (-5.65%),
  $52,796 * (1 - 0.0565) = $49,813, rounded to $49,800.
  Panic rarely ends in a single day, so the $50k level breaks, but the
  pace halves as sellers exhaust and the slide stalls near $49,800.
- Invalidation: a reclaim of $55k proves the call wrong.

No network access is used at run time: the sandbox has none, and the
forecast is the text authored at entry time. The program only writes it.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes Dec 6 at $49,800. Down 11.3% in 24h to $52,796 on "
    "$77B volume, breaking $55k after a month-long slide from $80,400. "
    "Panic rarely ends in a day: at half today's pace, $50k breaks and "
    "the slide stalls near $49,800. Wrong if BTC reclaims $55k."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    if not (1 <= len(ENTRY_TEXT) <= 280):
        raise SystemExit(
            f"entry text is {len(ENTRY_TEXT)} chars, outside the 1-280 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
