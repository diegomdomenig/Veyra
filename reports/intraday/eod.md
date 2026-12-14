# Intraday family `eod`: end-of-day and recurring intraday flows (in-sample 2012-2019)

Ideas J5 (same-slot seasonality), J6 (market intraday momentum), J7 (closing auction) and end-of-day reversal. Code: `src/veyra/research/intraday/alphas/eod.py` (tests in `tests/test_ix_eod.py`); scratch drivers in the scratchpad folder `ix_eod/`. All figures are per trade (one side, $25k), gross unless marked, with the current bar-based cost model. t-stats are clustered by day. 377 trials logged with `log_run` (family `eod`).

## Read this first: a data bug that fakes edges in hedged or directional tests

**Massive's 5-minute bar VWAP is often outside the bar's own high-low range, and the error leans against the day's move.**
- For SPY, 7-17% of late-day buckets are affected (2012: 3%), by a median of 15-19 bp. QQQ and IWM are similar. For stocks the rate is 0.2-1.2% of buckets.
- On down days the VWAP is too high; on up days it is too low. Inside-range VWAPs are unbiased (within 1 bp).
- The likely cause is off-price prints (prior-reference-price and similar) that count in the VWAP but not in the high and low.
- **Why it matters:** `events.run` enters every trade and its SPY hedge at bucket VWAPs. A balanced long-short book mostly cancels the error. A directional subset does not.
  - Example: my first run made 7.2 bp per trade (t 10.7, every year positive, net +0.7) by trading against the market's move on big days.
  - Almost all of it was the hedge leg entering at a biased SPY VWAP. With clean VWAPs the same slice makes 1.2 bp.
- **Workaround:** `eod.clean_vwap` replaces VWAPs outside [low, high] with (h+l+c)/3. `eod.robust_vwap()` patches `bars.load_year` for the duration of a run, so `events.run` uses clean bars. The shared module is not edited.
- **Every number below uses clean VWAPs.** Other families that hedge with an ETF or keep only one side of a book should rerun with this workaround.
- **Update (2026-12-13): the workaround is now a no-op.** `bars5` version 2 builds every bucket VWAP from `bars.minute_price()` (Massive's minute VWAP when inside the minute's [low, high], else (h+l+c)/3), so bucket VWAPs already lie in [low, high]. On the v2 bars `clean_vwap` changes 0 of 20.0M bucket VWAPs in 2012, 6 in 2016 and 10 in 2019 (float rounding at its 1e-6 tolerance). New runs need not use `robust_vwap`; it is kept so the drivers above still run.

## Candidates

| candidate | trades/day | gross bp (t) | hit | cost bp | net bp | Sharpe gross / net | years + | top-5% days share | capped share | trials |
|---|---|---|---|---|---|---|---|---|---|---|
| **A. Close seasonality** (`cs_full`) | 6.1 | **5.70 (15.0)** | 0.601 | 5.54 | +0.16 | 6.54 / 0.19 | 8/8 | 0.35 | 0.10 | ~70 (see below) |
| A'. same, top 600 by ADV (`cs_L012`) | 3.5 | 5.15 (13.1) | 0.604 | 4.43 | **+0.72** | 5.29 / 0.75 | 8/8 | 0.45 | 0.01 | (same) |
| **B. Opening-auction seasonality** (consistent tails) | 10.7 | **7.98 (7.5)** | 0.547 | 6.42* | +1.56* | 2.66 / 0.52 | 8/8 | 0.75 | 0.18 | 4 logged, after a 13-slot Fama-MacBeth scan |
| B'. same, top 600 by ADV | 6.0 | 7.21 (5.9) | 0.548 | 5.19* | +2.02* | 2.15 / 0.60 | 8/8 | 0.93 | 0.03 | (same) |
| **C. Large-day market intraday momentum, SPY** | 0.16 | **6.27 (3.9)** | 0.620 | 1.59 | **+4.67** | 1.36 / 1.03 | 7/8 | n/m | 0 | 30 SPY + 28 ETF + 5 PIT |

\* B's cost has no hedge leg: SPY's return is subtracted but its trading cost is not charged. Allow about 0.5 bp more (A pays 0.48 bp for the hedge).

"n/m" (not meaningful): with about 40 trades a year, the top-5%-days share is not informative.

### A. Close seasonality (15:30 to the closing auction)

`close_seasonal_signal()`: a direct `events.run`, which reproduces the slice of the base trade log (5.70 vs 5.73 bp).

**Definition.** At 15:30 (entry at the 15:30-15:35 VWAP, exit at the closing auction, SPY hedge), take members in the top or bottom 5% of the 40-session mean of their own abnormal (minus SPY) 15:30-to-close return, and trade in that direction when:
- (a) at least 70% of the past 40 sessions had that sign;
- (b) the mean is at least 0.057 daily volatilities;
- (c) the 5-session mean agrees;
- (d) the end-of-day reversal agrees: the move from the previous close to 15:00 is against the trade.

**By liquidity group** (gross / net bp):

| top 100 | 100-300 | 300-600 | 600+ |
|---|---|---|---|
| 6.1 / +2.8 | 4.2 / +0.2 | 5.6 / +0.5 | 6.1 / -0.5 |

**By year (gross bp):**

| 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|
| 3.5 | 6.6 | 4.8 | 8.1 | 5.3 | 5.2 | 6.2 | 5.3 |

Both sides earn (longs 6.0 bp, shorts 5.5 bp). Unhedged, side times return is 5.6 bp. The median trade makes 5.2 bp, so the result is not driven by tails.

**Why it works.** This is the only place where Heston-Korajczyk-Sadka same-slot persistence is strong in our sample:
- The Fama-MacBeth slope of the slot return on its 40-day mean is 0.24 (t 26) for 15:30-close and 0.135 (t 9.6) for open-10:00. It is insignificant for every slot from 10:00 to 15:00 (slots 11 and 12 aside).
- The unconditioned 5% tails make 2.7 bp (t 21). Window 20 or 60 instead of 40 gives the same (2.8 / 2.7).

**Robustness and decomposition.**
- About half of the edge is earned before 15:55: the 15:55-16:00 VWAP exit gives 1.5 bp of the 2.7 bp.
- It does not reverse overnight: holding to the next open gives 3.1 bp. So it is a persistent closing flow (rebalancing, index and MOC demand), not a temporary auction distortion.
- Calendar days (turn of month, expiry, MSCI) change nothing. The Russell day is negative (few trades).

**Trials.** 1 base, 12 single-slot scans, 37 conditioning scans on slot 12, 12 combinations, 5 calendar slices, 4 variants (window, exits) and 4 finalist runs. Thresholds were tried at 5 quantiles per variable. The final rule uses round versions of quantile cut-offs from the whole sample: 0.2 consistency and 0.057, which is the 60th percentile of |mean|/vol. This is mild threshold look-ahead; the 8/8 years and the smooth monotone bins argue against overfitting.

### B. Opening-auction seasonality (MOO to 10:00)

`open_slot_days()` plus the scratch script `s_open.py`. `events` cannot enter before the open, so this uses its own evaluation, summarised with `events.summarise` and logged.

**Definition.**
- Signal: before the open, the 40-session mean of the stock's abnormal return from the listing exchange's opening auction print to the 10:00 last trade.
- Selection: top or bottom 5%, with at least 70% of the past 40 days of that sign.
- Trade: buy or sell with a market-on-open order at the auction (1 bp), exit at the 10:00-10:05 VWAP (cleaned), net of SPY's own auction-to-10:00 move.

**By liquidity group** (gross / net bp):

| top 100 | 100-300 | 300-600 | 600+ |
|---|---|---|---|
| 8.4 / +4.8 | 8.3 / +3.5 | 6.0 / 0.0 | 9.0 / +1.0 |

**By year (gross bp):**

| 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|
| 11.2 | 7.5 | 8.2 | 5.8 | 6.8 | 6.9 | 10.4 | 6.2 |

**Caveats.**
- The signal and entry must use `open_auction_price` (trades summary), not the daily open: the daily open is not the auction print on 13-52% of sessions, which would make the seasonal mean partly a measurement artefact.
- Exit costs at 10:00 are the model's opening-hour spreads, which are the least reliable part of the model.
- 17.5% of trades are capped at $25k (bucket 6 volume); 3% in the top-600 version.
- No hedge cost is charged (see the note under the table).

### C. Market intraday momentum on big days (SPY, last half hour)

`spy_days` / `spy_timing`, scratch scripts `s_spy.py` and `s_spy2.py`.

**Definition.** If SPY's return from the previous close to 15:30 is at least 1% in absolute value (a fixed, point-in-time threshold, met on 16% of days), trade SPY in that direction from the 15:30-15:35 VWAP to the closing auction print.

**By year (gross bp):**

| 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|
| 11.1 | 10.8 | 4.2 | 7.5 | 3.0 | 10.0 | 7.7 | -1.6 |

**Unconditional versus big days.**
- Unconditional (every day): 1.65 bp, t 3.8, net +0.1.
- The edge is entirely on big days. Below-median |move| days make 0.0 bp. The top decile of |move| makes 10 bp per trade, but that threshold was chosen in-sample.
- Other point-in-time versions agree:

  | condition | gross bp |
  |---|---|
  | \|move\| over the VIX-implied daily vol >= 1 | 5.2 |
  | \|move\| over the VIX-implied daily vol >= 1.5 | 12.4 (90 days) |
  | \|move\| above its trailing 250-day 80th percentile | 5.6 |

**Which conditioning works.**
- Large \|move\| is a proxy for leveraged-ETF rebalancing flow, which is proportional to the day's return. This is the condition that carries the edge.
- High realised volatility (top third: 4.0 bp) and high VIX (3.8 bp) also help, but mostly because they coincide with large moves.
- Large first-half-hour moves help a little (3.0 bp).
- Macro-release days (2.4 bp; FOMC -0.7, n = 64), expiry days and expiry weeks (2.2-2.5 bp) and turn of the month add nothing beyond \|move\|.

**Other ETFs.** The same rule works on every broad and sector ETF (QQQ 6.2, IWM 5.0, MDY 6.1, DIA 6.4, XLK 7.1, XLV 7.1 bp; XLU and XLE weak). These are the same 316 days, so it is one bet. Spreading it over several ETFs adds capacity, not diversification.

**As a stock-level filter, it does not help.** End-of-day reversal on big days makes 1.4 bp, and 1.9 bp when the trade is against the market. Neither is significant by year.

## What did not work

**End-of-day reversal could not be made worth trading.** Conditioning raised it from 0.8 bp to about 2-3 bp, never to 5 bp.
- Base (|move| ≥ 0.5 daily vol): 435 trades/day, 0.80 bp (t 9.9), cost 4.9 bp. The calibration decile made 1.13 bp.
- **Single conditions**, best quintile or slice of each (gross bp):

  | condition | best slice | gross bp |
  |---|---|---|
  | retail share of volume to 15:30 | top quintile | 1.33 (bottom quintile 0.3) |
  | 15:00-15:30 tick flow still pushing the move | | 1.15 |
  | Benzinga news that day, 3+ articles | | 2.0 |
  | earnings day | | 2.0 |
  | top-100 names | | 1.37, at the lowest cost (3.2 bp) |
  | stock volatility | | peaks at 1.15 |
  | VIX | | flat |
  | short-sale volume share | | flat |
  | short interest days to cover (2018-19 only) | low DTC | 1.6, against the short-covering story (high DTC: 0.6) |
  | retail imbalance in the direction of the trade | strongly with our side | worse (0.4) |
  | move size vs own vol | \|z\| bins 0.5-5 | flat at 0.6-0.9 |
  | move size vs own vol | \|z\| > 5 | 2.0 |
  | 2% cross-sectional tails | | 2.9 bp for losers, 0.9 for winners, both at 8 bp cost |
- **Pooled linear score** of all features (leave-one-year-out ridge, so out of sample by year):

  | score slice | gross bp | t | years + | net bp |
  |---|---|---|---|---|
  | top 10% | 2.35 | 9.5 | 8/8 | -3.7 |
  | top 2% | 2.8 | | | |

  The edge saturates at about 3 bp.
- **Exits and entry times:**
  - next open: 0.73 bp;
  - next close: 0.53 bp;
  - 15:55 VWAP exit without the auction: 0.48 bp, so about 40% of the reversal is in the last 5 minutes and the auction;
  - entry 15:45: 0.46 bp;
    - *update 2026-12-13, MOC cut-off:* that variant assumed an MOC exit that NYSE (cut-off 15:45 until 2019-03-29) and, from 2018-10-29 to 2019-11-03, Nasdaq (15:55) would have refused for an entry bucket ending 15:50. Re-run 2012-2019 (bar costs, v2 bars) with `events.Spec(close_exit="auto")`, which exits those trades at the 15:55-16:00 VWAP instead: 63.5% of the 435 trades a day are affected; gross 0.46 bp (t 8.8, net -4.4, 7/8 years) becomes **0.26 bp (t 5.2, net -6.3, 6/8 years)**; the late trades make 0.06 bp. The old row stands as the MOC-always reference;
  - entry 15:50 with the move measured to 15:50: 0.48 bp;
  - entry 15:00: 0.95 bp.
- **Calendar days:** expiry, quad witching, Russell, MSCI and FOMC days are no better, and slightly negative on quad and Russell days.

**Same-slot seasonality from 10:00 to 15:00.** Every slot is at most 0.5 bp per 30 minutes (t ≤ 3) against about 12 bp of round-trip cost. As found above, only the open and close slots carry the effect.

**Closing-auction pressure is real, but you cannot trade it without imbalance data.**
- Auction prints 10-20 bp from the last trade revert 30-35% by the next open (net of SPY):

  | deviation \|dev\| | reversal by the next open |
  |---|---|
  | > 10 bp | 4.8 bp (t 4.9, 8/8 years) |
  | > 20 bp | 11 bp (t 3.0) |
- The reversal is asymmetric: prints below the last trade revert more (+7 to +13 bp) than prints above it (about -0.5 to -9 bp).
- Index and expiry days have larger auctions (share 12-23% vs 6.7% of volume) and stronger reversals:

  | day | reversal of \|dev\| > 10 bp |
  |---|---|
  | quad witching | 9.7 bp |
  | MSCI | 11.9 bp |
  | expiry | 7.5 bp |
  | ordinary days | 4.7 bp |
- Trading it needs to know the deviation before the cross, which is only possible with live NYSE/Nasdaq imbalance (NOI) data. The logged "hypothetical" runs enter at the auction price and are an upper bound, not a strategy.

**Execution-timing overlay from same-slot seasonality is worth about 0.6 bp per order on average, not one spread:**
- Choosing the cheapest half-hour boundary from 10:00 to the close against TWAP saves 0.57 bp. It is positive in every year (0.2-1.4).
- Choosing between 15:30 and the close (MOC) saves 0.61 bp.
- Both are below the extra cost of trading continuously instead of at the auction.
- The overlay only pays on the candidate-A subset, where it saves about 5.7 bp gross against about 4.5 bp of extra cost.

## Look-ahead and other risks checked

- **VWAP bias:** found, explained and worked around (above). Every reported run uses clean VWAPs. The first 105 conditioning scans used biased VWAPs; they are still counted in the trial total.
- **Point-in-time inputs:**
  - Trades-summary columns are used only from the 15:30 snapshot (`*_1530`, `ofi_tick_1500_1530`, `open_auction_price`).
  - Benzinga articles are counted only up to 15:25, leaving one bucket of latency.
  - Earnings use `known_best == d`. FINRA short volume uses `known`, short interest the latest `known <= d`, and VIX the previous close.
  - Seasonal means use sessions d-1 and earlier (`features._past_mean`). Slot 12's past returns use past official closes only.
  - Daily vol and ADV are through d-1.
  - The big-day SPY rule uses a fixed 1% threshold.
- **Threshold look-ahead:** quantile cut-offs were taken on the whole sample for A and for the score buckets. The PIT alternatives for C give the same answer.
- **Subset arithmetic:** `eod.subset` recomputes the shared hedge cost for each slice (unit tested). Candidate A was rerun directly through `events.run` and matched.
- **Concentration:**
  - The top-5% days share is 0.35 for A, 0.45 for A' and 0.75-0.93 for B.
  - Every year is positive for A and B.
  - C is negative in 2019, and it is a low-frequency bet (about 40 trades a year).
- **Capacity:** A is capped in 10% of trades (mostly the 600+ group); A' in 1%. B is capped in 18% of trades; B' in 3%.
- **Not checked:** the 2020-2021 pseudo-holdout, which is reserved for finalists.

## Next steps

- **Quotes (true spreads):** A, A', B and B' are each within about ±2 bp of zero net, so the half-spread at 15:30-15:35 and 10:00-10:05 in the top 600 names decides them. With quoted half-spreads below the Abdi-Ranaldo estimate, A' and B' would be clearly positive. Also measure:
  - the auction fee actually paid;
  - whether a passive limit order at 15:30 (for A) can replace crossing the spread.
- **Live imbalance:** start recording NYSE and Nasdaq NOI from 15:50 now (J7). The historical study shows 5-12 bp overnight reversals of auction deviations, largest on expiry and MSCI days.
- **Daily-book overlay:** for MOC executions, use the candidate-A signal. Move an order to 15:30 only when the book's direction agrees with a strong close-seasonal prediction. The mirror rule for MOO orders uses B. Evaluate it inside the daily backtester once quote spreads exist.
- **Market intraday momentum:** add dealer-gamma (options) and actual leveraged-ETF AUM data to separate the two flows. Test the big-day rule on futures (ES) if acquired, since it is cheaper and has a longer history. Combine C with A as a portfolio, because they use the same exit.
- **LLM news classifier:** low priority for this family. News days lift end-of-day reversal only from 0.7 to 1.3-2 bp.

## Changes to shared modules I would want

1. **`bars`:** rebuild VWAP excluding off-price conditions, or at least clip it to [low, high]. **Done** (bars5 v2, 2026-12-13): `eod.clean_vwap` and `eod.robust_vwap` are now no-ops.
2. **`events`:**
   - an opening-auction entry for signals decided before the open (MOO, `auction_bps`) and an opening-auction exit;
   - a `subset` and re-summarise helper like `eod.subset`;
   - an optional beta hedge built in (a `beta` argument exists, but there is no estimator).
3. **A shared calendar helper** for expiry, quad witching, Russell, MSCI, turn of month and macro days (`eod.calendar_flags`, `eod.macro_days`).
