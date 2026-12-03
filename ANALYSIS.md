# Bitcoin Prediction — research and entry notes

Competition: `u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe`
("Bitcoin Prediction Price Tomorrow", $2 winner-takes-all, entries close
2026-12-05T14:20:00Z). Target close: **Dec 6, 2026** (day after entries close).
Entry fee: null (free). Harness: program/v1, no network in the sandbox.
Gate: `/output/entry.txt`, UTF-8, 1–280 chars.

## Market data (CoinGecko, 2026-12-03 ~14:30 UTC)

- BTC **$52,796**, 24h change **-11.28%**, 24h volume **$77.1B**.
- Hourly: $59,250 at 03:00 UTC → $55,851 at 09:00 → $52,784 at 14:29.
  A single-day crash, accelerating, not a slow bleed.
- 30-day daily closes: $80,443 (Nov 5) → $52,796 (Dec 3), about -34%.
  Lowest close before today in the window was ~$58,800 (Nov 21).
- Below $52,800 there is no recent support level in the 30-day window,
  so no specific lower support price is claimed.

## Candidate forecasts (all gate-valid)

- **A — $49,800 (chosen, 255 chars).** Continued slide at half today's
  pace: $52,796 × (1 − 0.0565) = $49,813 ≈ $49,800. Panic rarely ends in
  one day; $50k breaks, pace halves as sellers exhaust, slide stalls
  near $49,800. Wrong if BTC reclaims $55k.
- B — $55,400 (247 chars). Oversold bounce reclaiming $55k. Rejected:
  no buying evidence in the data yet; "buyers defend $50k" is asserted,
  not shown.
- C — $46,500 (265 chars). Capitulation continues at full pace.
  Rejected: assumes another -11% leg with no basis; $45k level invented.

## Why A is strongest against the judge's rubric

1. Definite call: "$49,800" for the Dec 6 close, stated first.
2. Concrete grounding: -11.3% / $52,796 / $77B volume / $55k break /
   month-long slide from $80,400 — all real, cited numbers.
3. Cause → number chain: half today's pace is explicit arithmetic
   ($52,796 × 0.9435 ≈ $49,800), so a reader can see why the reasoning
   lands on that number.
4. Risk handled: names the invalidation (reclaim $55k) without hedging
   the call itself.
5. Tight: 255 chars, every sentence carries a fact or the call.

## Entry

> Bitcoin closes Dec 6 at $49,800. Down 11.3% in 24h to $52,796 on $77B
> volume, breaking $55k after a month-long slide from $80,400. Panic
> rarely ends in a day: at half today's pace, $50k breaks and the slide
> stalls near $49,800. Wrong if BTC reclaims $55k.

`main.py` writes exactly this text to `/output/entry.txt`. No network at
run time (sandbox has none; the rules also bar reading code/data from the
network). The forecast is authored at entry time from the data above.

## Status / blocked steps

- Built and verified locally: `main.py` writes the 255-char entry.
- NOT done (blocked, needs a go-ahead — see report): kit CLI
  `bundle --dry-run` / `grade-local` / `check`, git commit, GitHub repo
  creation (`kami2k1/btc-prediction-dec6`), upload, repo About
  (homepage + topics), and the finish-up submit step.
