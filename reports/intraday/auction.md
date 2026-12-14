# Auction family: strategies traded only at the opening and closing auctions (J1 and relatives)

In-sample 2012-2019 only. Every trade enters and exits at an auction:
- **overnight leg "on":** market-on-close (MOC) at d-1, then market-on-open (MOO) at d;
- **intraday leg "id":** MOO at d, then MOC at d.

Costs are `CostModel.auction_bps`, 1 bp a side, so a round trip costs 2 bp. Books are balanced long-short; where they are not, the net is hedged with SPY at its auctions. Returns use the true opening-auction print from `trades.scan()`, falling back to the daily open where there is no print, and the official close.

Code: `src/veyra/research/intraday/alphas/auction.py` (evaluator, signals and candidates) and `_auction_data.py` (a compact dataset, built once). Tests: `tests/test_ix_auction.py`. Scratch scripts: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_auction\`. **147 runs are logged** in `runs.parquet` under family `auction`.

## Results first

1. **Overnight/intraday "tug of war": robust in every year, and it grows in the tails.**
   - The signal is the mean opening-auction overnight return over the last 252 sessions.
   - Stocks with high values keep earning overnight and give it back intraday; stocks with low values do the reverse (Lou, Polk & Skouras).
   - Hold the 1% tails overnight and the reverse intraday: 7.2 bp gross per trade (t 6.6), 5.2 bp net. That is a net Sharpe of 1.7, positive in 8/8 years.
2. **A composite adds about 1.5 bp.** It adds retail imbalance, the last-15-minute flow, momentum, the closing-auction dislocation and volatility. At the 1% tails it makes 8.6 bp gross (t 8.1), 6.6 net, a net Sharpe of 2.2, positive in 8/8 years. Its parts were chosen after the single-signal screen, so discount it.
   - **Corrected 2026-12-13 (MOC cut-off):** with the overnight leg decided strictly before NYSE's cut-off (15:40 for NYSE listings before 2019-04-01, see "Look-ahead"), it makes **8.4 bp gross (t 8.1), 6.4 net**, net Sharpe 2.2, 8/8 years; at 2% 7.2 bp (t 8.6), 5.2 net.
3. **Earnings gaps continue; they do not reverse.**
   - Signal: the pre-market gap at 09:25 (last trade before 09:25 over the previous close) of names with an earnings release since the close.
   - Follow gaps beyond 4 overnight volatilities, MOO to MOC: 23.8 bp gross (t 3.8), 4.2 trades a day, positive in 8/8 years.
   - Beyond 6 volatilities: 34.5 bp (t 4.0, 2.7 trades a day).
   - P&L is concentrated: the best 5% of days carry more than all of it.
4. **The closing-auction dislocation reverses the next day.**
   - Signal: session d-1's closing print over its last continuous trade.
   - Fade the 1% tails MOO to MOC at d: 4.9 bp gross (t 5.7), 2.9 net, 8/8 years.
   - The same signal reverses more strongly overnight (7 bp for the close over the 15:30-16:00 VWAP), but that is **not tradable at an auction**: it is known only after the closing auction you would have traded in.
5. **Capacity is the binding constraint, not cost.**
   - About a third of trades in the cross-sectional candidates exceed 10% of the smaller auction's dollar volume at $25k. The bottleneck is the opening auction: the median is about $0.4M for tug-of-war names.
   - The edge on the trades within the cap is **larger**: 9.2 bp versus about 3.5 bp for capped trades in the tug of war. So the edge does not come from illiquid names, but the size of the book is limited.

## Candidates

| candidate | trades/day | gross bp | t | hit | cost bp | net bp | Sharpe gross | Sharpe net | yrs+ /8 | top-5%-days share | capped |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A. Tug of war, 1% tails (on + id) | 39.7 | 7.22 | 6.6 | 0.515 | 2.02 | 5.20 | 2.32 | 1.67 | 8 | 0.86 | 0.357 |
| A'. Tug of war, 2% tails | 79.4 | 5.62 | 6.4 | 0.514 | 2.01 | 3.60 | 2.28 | 1.46 | 8 | 0.88 | 0.336 |
| B. Composite, 1% tails (on + id), as first run: overnight leg decided at 15:45 for every name | 38.0 | 8.58 | 8.1 | 0.535 | 2.02 | 6.56 | 2.87 | 2.19 | 8 | 0.70 | 0.323 |
| **B. Composite, 1% tails, re-run 2026-12-13 with the decision before the MOC cut-off** | 38.0 | **8.42** | 8.1 | 0.534 | 2.02 | **6.40** | 2.85 | 2.17 | 8 | 0.70 | 0.322 |
| B'. Composite, 2% tails, as first run | 77.9 | 7.14 | 8.5 | 0.533 | 2.01 | 5.13 | 2.99 | 2.15 | 8 | 0.66 | 0.299 |
| **B'. Composite, 2% tails, re-run 2026-12-13 (cut-off-safe)** | 77.9 | **7.23** | 8.6 | 0.532 | 2.01 | **5.23** | 3.06 | 2.21 | 8 | 0.65 | 0.300 |
| C. Earnings pre-market gap follow, \|z\| > 4 | 4.2 | 23.81 | 3.8 | 0.532 | 2.64 | 21.18 | 1.59 | 1.42 | 8 | 1.37 | 0.010 |
| C'. Same, \|z\| > 6 | 2.7 | 34.49 | 4.0 | 0.543 | 2.77 | 31.72 | 1.77 | 1.63 | 8 | 1.23 | 0.007 |
| D. Close-dislocation fade next day, 1% tails | 18.4 | 4.90 | 5.7 | 0.518 | 2.01 | 2.89 | 2.04 | 1.20 | 8 | 0.91 | 0.379 |

How to read the table:
- t is the day-clustered t of the gross return (each day's mean trade is one observation).
- Cost is 2 auction sides plus the shared SPY-hedge cost. It is above 2 bp only for C, which is unbalanced.
- Capped means $25k exceeds 10% of the dollar volume of the smaller of the trade's two auctions.
- Re-run any row with `auction.run_candidate(auction.View(), key)`; the keys are in `auction.CANDIDATES`. Since 2026-12-13 the composite runs cut-off-safe by default; `run_candidate(v, "composite_1pct", cut="1545")` reproduces the original rows exactly.
- **Note 2026-12-13.** Only B's overnight leg read data near the close (the 15:30-15:45 flow and return of d-1). With NYSE's 15:45 cut-off before April 2019, those parts now end at 15:40 (15:25-15:40) for NYSE and NYSE American listings in 2012 to March 2019: 63% of member-sessions. About a third of the 1% overnight trades change names. The overnight leg moves from 6.82 to 6.49 bp at 1% (5.74 to 5.94 at 2%); the intraday leg is unchanged. A, C and D decide before the open (A's signal is known from d-1's open) and are unaffected. Runs: family `bundle_cutoff` in `runs.parquet`.

Gross bp by year:

| candidate | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| A, 1% | 9.0 | 9.4 | 13.9 | 8.0 | 3.4 | 8.7 | 1.6 | 3.7 |
| B, 1% | 9.9 | 11.2 | 13.3 | 9.3 | 5.3 | 10.0 | 5.6 | 4.0 |
| B, 1%, cut-off-safe (2026-12-13) | 10.6 | 11.2 | 12.8 | 8.8 | 4.3 | 10.1 | 5.9 | 3.4 |
| C, z 4 | 67.8 | 6.5 | 13.4 | 17.1 | 4.6 | 42.1 | 24.8 | 27.2 |
| D, 1% | 5.7 | 5.1 | 4.9 | 7.9 | 2.5 | 3.7 | 3.6 | 5.7 |

Gross bp by liquidity group (rank of the 21-day dollar volume among members):

| candidate | top 100 | 101-300 | 301-600 | 601+ | within the cap |
|---|---|---|---|---|---|
| A, 1% | 6.5 | 10.5 | 7.4 | 6.2 | 9.2 (64% of trades) |
| B, 1% | 7.8 | 9.5 | 11.1 | 6.9 | 9.7 |
| B, 1%, cut-off-safe (2026-12-13) | 6.7 | 8.4 | 11.2 | 7.0 | 9.3 |
| C, z 4 | 19.2 | 29.3 | 15.4 | 29.0 | 24.4 |
| D, 1% | 4.7 | 5.6 | 3.6 | 5.3 | 4.9 |

### Definitions, code and trials

**A. Tug of war** (`cand_tug_of_war`; 34 + 11 + 5 runs).
- **Signal:** s = the mean of `r_on_a` (previous close to the opening-auction print, with splits and dividends) over sessions d-252 to d-1. It is known from d-1's open.
- **Overnight leg:** buy the top q and sell the bottom q of d-1's members at d-1's close; exit at d's opening auction.
- **Intraday leg:** sell the top q and buy the bottom q at d's opening auction; cover at d's close.
- **Choice of window:** 252 sessions was chosen from 5, 21 and 252 in a 5% screen of all four own- and cross-leg combinations (12 runs).
  - 126 and 504 sessions confirm it: 4.8 and 5.7 bp at 2% (5.6 for 252).
  - Scaling by volatility helps in the wide tails but hurts at 1-2%.
- **Asymmetry:**
  - overnight, the long top names (+9.2 bp) carry it and the short side makes +2.2;
  - intraday, shorting the top names (+13.4 bp) carries it and the long side makes +4.3.
- **By weekday:** the overnight leg is strongest over the weekend (Monday 10.9 bp, Friday 2.1).

**B. Composite** (`cand_composite`; 12 runs, built after about 60 single-signal runs).
- **Overnight leg:** the tails of the mean cross-sectional percentile rank of five parts; at least three must be present:
  - s (above);
  - momentum over months 12 to 2;
  - session d-1's Boehmer-Jones-Zhang-Zhang (BJZZ) retail imbalance to 15:30 (`retail_oib_1530`);
  - minus the signed flow from 15:30 to 15:45 of d-1 (bulk volume classification on 5-minute bars);
  - minus the return from 15:30 to 15:45 of d-1.
- **Intraday leg:** the tails of minus the mean rank of three parts; at least two must be present:
  - s;
  - session d-1's closing-auction dislocation (D below);
  - 63-session volatility.
- **Overlap of the parts:** they overlap little with s. Rank correlations with s are 0.45 for momentum, 0.10 for volatility, 0.05 for retail imbalance and 0.01 for the dislocation.

**C. Earnings gap follow** (`cand_earnings_gap`; 16 fade + 12 follow at MOO + 7 post-open runs).
- **Selection:** a name is eligible when it has an earnings release with `known_best == d` that is not inside d's session.
- **Gap:** pm_gap = the last trade of a minute bar *starting* before 09:25 over the previous close (with splits and dividends), minus the cross-sectional median, over the 63-session overnight volatility.
- **Trade:** buy if pm_gap > z, sell if pm_gap < -z, MOO to MOC, with an SPY hedge.
- **How the side was chosen:** the gap *fade* was tested first and lost in 0/8 years. Following the gap is the sign flip of that screen; it is consistent with the earnings-drift and news-drift literature, but it was chosen after the fact.
- **Both sides work:** shorting gap-downs makes 24.0 bp and buying gap-ups 23.7.

**D. Close-dislocation fade** (`cand_close_dislocation`; 7 runs, plus 6 information-only runs).
- **Signal:** session d-1's closing-auction print (`close_auction_price`) over its last continuous trade (`last_regular`), over the 63-session close-to-close volatility. Both are known after d-1's close.
- **Trade:** sell the top 1% and buy the bottom 1%, MOO to MOC at d.

### Edge per trade against tail depth (gross bp)

| strategy | 20% | 10% | 5% | 2% | 1% | notes |
|---|---|---|---|---|---|---|
| A, overnight leg (on <- s) | 2.91 | 3.67 | 4.20 | 4.87 | 5.72 | |
| A, intraday leg (id <- -s) | 3.31 | 4.33 | 5.06 | 6.38 | 8.80 | |
| A, both legs | 3.11 | 4.00 | ≈4.6 | 5.63 | 7.26 | |
| B, overnight leg | | 3.73 | 4.71 | 5.74 | 6.82 | |
| B, intraday leg | | 5.47 | 6.42 | 8.50 | 10.23 | |
| B, both legs | | 4.60 | 5.57 | 7.14 | 8.58 | |
| B, overnight leg, cut-off-safe (2026-12-13) | | | | 5.94 | 6.49 | 10% and 5% not re-run |
| B, both legs, cut-off-safe (2026-12-13) | | | | 7.23 | 8.42 | |
| D, close-dislocation fade (id) | | 2.56 | | 4.05 | 4.90 | |
| Retail imbalance to 15:30 -> overnight | | 1.58 | | 1.76 | | flat: below cost |

The earnings gap follow (C) is cut by gap size, |z|, rather than by tail share:

| \|z\| > | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| gross bp | 5.9 | 9.7 | 16.3 | 23.8 | 34.5 | 48.1 |
| t | 0.5 | 1.9 | 2.7 | 3.8 | 4.0 | 4.5 |
| trades/day | 8.2 | 6.6 | 5.3 | 4.2 | 2.7 | 1.7 |

## What did not work

- **Intraday persistence on its own.** Trailing intraday returns predicting intraday returns made -0.5 to 1.8 bp, with t at most 1.3, for 5-, 21- and 252-day windows. Short windows of overnight persistence (5 and 21 days) were weak: 1.1-1.4 bp, 5-7 of 8 years. Only the long-window overnight signal is strong.
- **Fading pre-market gaps at the open (MOO).**
  - All gaps lose: -2.5 to -22 bp, because news and earnings gaps continue.
  - No-news gaps: +3 bp, t at most 1.4, noisy.
  - News gaps without earnings, followed: 5-14 bp, t 1.2-3.1, unstable.
    - The news effect is asymmetric. Down-gaps continue (+22.8 bp for the short side at |z| > 2), but up-gaps reverse (-8.1 bp for the long side). This was not tested further: it would be a post-hoc split.
- **Post-open gap trades** (event backtester, entry at the 09:35-09:40 VWAP, spread paid):
  - no-news fade: 10-12 bp gross but t 0.9-2.3, about 8-10 bp cost, 5-6 of 8 years;
  - earnings follow at |z| > 6: 20.7 bp (t 4.9), net 12.5.

  The pre-market MOO version of the earnings trade (C') is better: 34.5 bp at a 2.8 bp cost. The first minutes after the open carry much of the drift.
- **Close-to-open signals at 15:45** (all 2% and 10% tails):
  - the return since the open or since the previous close: |gross| at most 1.6 bp;
  - attention (abnormal volume to 15:45, the absolute return, news today): at most 2 bp;
  - tick-rule order-flow imbalance (OFI) to 15:30: -0.5 bp;
  - 15:30-15:45 flow and return: -1.1 to -1.4 bp (reversal);
    - re-run 2026-12-13 with the window ending before the MOC cut-off (15:25-15:40 for NYSE listings before April 2019), faded: return 2.8 bp at 2% (t 3.8; was 1.4) and 1.2 at 10% (was 1.1); flow 1.5 at 2% (was 1.1) and 1.0 at 10% (was 1.1). Still below the 2 bp cost;
  - BJZZ retail imbalance: +1.6-1.8 bp, t 5-10, in all 8 years, but flat in the tails and below the 2 bp cost;
  - holding stocks that report earnings tonight: -5 bp.
- **Beta split** (Hendershott, Livdan & Rösch):
  - long high beta and short low beta overnight, the reverse intraday, unhedged: 2.0-2.7 bp, t 2.1-2.4;
  - SPY held overnight: 2.9 bp a day (t 2.6), net 0.9;
  - SPY short intraday: negative.

  This is really market timing, below cost.
- **Other characteristics:**
  - 12-2 month momentum earns overnight (2.9 bp, 8/8 years), not intraday (-0.9 bp), as Lou, Polk & Skouras find;
  - volatility earns +1.9 bp overnight and -2.5 bp intraday, i.e. the beta split again;
  - one-month reversal and liquidity: nothing.
- **Akbas et al. reversal frequency.** The frequency over 21 days of positive overnight returns followed by negative intraday ones persists in its own legs: +2.9 bp overnight, -2.9 intraday. It is a short-window version of A. It predicts nothing close to close (-0.2 bp).
- **Closing-auction share.** The abnormal auction share (log share over its 21-day mean) predicts neither the next open nor the next day: |gross| at most 1.1 bp.

## Look-ahead and other risks checked

- **Decision times:**
  - Overnight trades use d-1 data only up to 15:45: `last_1530`, `retail_oib_1530`, 5-minute bars to bucket 74, and `r_on_a` through d-1. The intraday returns of d-1 are lagged one more row (`trailing_on_safe`).
  - Intraday trades use data through d-1's close, d-1's tick summary, news to 09:25 and pre-market bars *starting* before 09:25. They never use d's opening print.
  - The 15:45 cut-off is before NYSE's 15:50 MOC cut-off; 09:25 is before the 09:28 MOO cut-off.
  - **Correction 2026-12-13.** NYSE's MOC cut-off was 15:45, not 15:50, until 2019-03-29 (`r2_auction_orders`, from the minute-volume spike; Nasdaq: 15:50, 15:55 from 2018-10-29, 15:50 again from 2019-11-04). A decision on 5-minute bars to 15:45 was therefore *at* the cut-off for NYSE listings, not before it. The shared calendar is now `veyra.research.intraday.calendar` (`moc_cutoff`, `safe_bucket`), and the dataset carries the listing exchange and 15:40 fields (`_auction_data` v2). Overnight-leg signals use bars to the last bucket ending strictly before the cut-off (`View.cut1540`, `auction.at_cut`). Of the candidates only B used data after 15:30, and it is re-run above. Of the 15:45 screens under "What did not work", only the 15-minute flow and return were re-run; the others (return since the open or the previous close, attention to 15:45) were at most 2 bp and were left as they are.
- **Pre-market gap.** It is built as `(1 + r_on) * pm_last / open`, where `(1 + r_on) / open` is only the split and dividend factor over the previous close; the open cancels. It agrees with `pm_last / close[d-1] - 1` to within 1 bp on 98.9% of rows; the rest are split and dividend days. Its correlation with the realised auction gap is 0.90.
- **News and earnings.**
  - News: Benzinga `published` must be before 09:25. Articles from 20 minutes before the close count toward the next open.
  - Earnings: `known_best == d`, excluding releases timed inside d's session. Pre-2015 timing comes from the 8-K, per the README.
- **Opening-print artefacts.** For A and B, trading a persistent bias in the opening print is real P&L as long as we trade at that print. Even so:
  - the tug of war on daily-open returns gives a *larger* edge: 6.1 bp at 2%, against 5.6;
  - restricted to sessions where the print equals the daily open within 5 bp, it still makes 3.9 (overnight) and 5.1 (intraday) bp.
- **Concentration.**
  - The top-5%-days share is 0.7-0.9 for A, B and D, and 1.2-1.4 for C: the earnings trade's P&L comes from its best days.
  - There are no single-year blowouts except C in 2012 (68 bp).
- **Decay.** A and B are weaker in 2016 and 2018-2019 (A: 3.4, 1.6, 3.7 bp). Expect the pseudo-holdout to come in below the in-sample average.
- **Selection.**
  - B's parts were chosen from the screen.
  - C's side is the flip of a failed fade.
  - A's 252-day window was picked from 3 windows; neighbouring windows confirm it.
  - 147 logged runs in all. Combined books are logged as runs too, so independent trials number about 130.
- **Costs and capacity.**
  - The 1 bp per auction side is an assumption, not a measurement. Exchange auction fees are about 0.05-0.1 c/share (0.3-1 bp at $20), and we pay no spread.
  - Price impact in the auction is not modelled. The capped flag shows where it matters; the opening auction is small for names ranked 300+.
  - Shorts at MOO need a locate: the short-intraday side carries leg A's intraday edge.
  - SPY dividends are ignored in the hedge, as in `events`.

## Next steps

- **Live closing-imbalance data (J7).** The closing price over the 15:30-16:00 VWAP reverses overnight by 7.0 bp at 2% tails (t 10, 8/8 years), but only after the fact. With NYSE/Nasdaq imbalance messages (from 15:50), we could take the side opposite the imbalance with limit-on-close orders. Start recording NOI now; Massive keeps no history.
- **Quotes (true spreads):**
  - measure the opening-auction impact on the capped names, and the true cost of the post-open variants;
  - check whether the pre-market gap measured at the 09:25 mid beats the last trade.
- **LLM news classifier.** The news-gap asymmetry (bad-news gaps continue, good-news gaps reverse) and the earnings follow are exactly where a classifier of the overnight article's tone and type (guidance, M&A, analyst) could separate continuation from reversal. Earnings surprise fields are not point in time (bulk-edited), so a headline-based surprise would be cleaner.
- **Execution overlay for the daily book.**
  - Signal A's overnight and intraday tilts tell the daily book *when* to trade a name. Buy high-s names at the close rather than the open, and sell them at the open.
  - Within the daily book, choosing between MOC and MOO for each order by s should be worth a few bp per trade at no extra turnover.
- **Pseudo-holdout:** A (1%) and C (z 4) are the finalists to open on 2020-2021.

## Changes to shared modules I would want

- **`events`:**
  - an auction-to-auction mode (entry `"open_auction"`, exits `"close"` and `"next_open_auction"`) using `trades.open_auction_price`, so that auction strategies run through the common backtester rather than this family's `trade_log`;
  - a `capped` rule for auction legs: the notional against the auction's dollar volume, not the next bucket's.
- **`bars` or a pre-market product:** a pre-open snapshot per security-session (last trade, VWAP and volume to 09:25), so pre-market gaps are standard. `_auction_data.py` builds it from the flat minute files.
- **`calibrate.news_counts`:** a cut-off parameter. It counts articles up to 09:30, which is too late for MOO decisions; this family uses 09:25.
