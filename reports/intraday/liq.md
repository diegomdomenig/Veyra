# Family liq: liquidity provision, fading no-news moves (J9, J14, J8 no-news half)

In-sample 2012-2019 only. Gross figures are per trade (one side traded, SPY-hedged with beta 1). Net figures use the current bar-based cost model (half-spread x1, impact 0.5 sigma sqrt($25k / ADV), fees 0.2 bp, auction 1 bp). Code: `src/veyra/research/intraday/alphas/liq.py`. Scratch scripts: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\ix_liq\`. 248 trials are logged under `family="liq"` in `data/research/intraday/runs.parquet`.

## Results first

1. **The calibration's no-news fade has look-ahead in its news filter.** `calibrate.news_vs_nonews("nonews")` drops a name if it has an article *at any time that session*, including articles published after the trade.
   - With a point-in-time filter (no article from the previous close to the end of bucket k-1, no earnings release known by then), the same trades make **2.20 bp at 30 minutes (t 8.7) and 2.49 bp to the close (t 4.6)**. The calibration reports 2.70 bp and 3.46 bp.
   - The ~10 trades a day that the point-in-time filter keeps but the calibration drops (an article appears later that day) lose **-8.8 bp at 30 minutes and -17.4 bp to the close**, in every year.
   - So the honest baseline is about 2.2 bp per trade, not 2.7.
2. **A transparent rule makes 19 bp per trade, held to the close (C1).** It fades a no-news 15-minute move that *extends* a move already under way since the previous close, yesterday and over the past week.
   - Gross: **18.9 bp per trade, t 6.9**, 7.5 trades a day, positive in 8 of 8 years.
   - Net: **12.4 bp per trade**, Sharpe 1.94 gross and 1.30 net.
   - **But it decays: 2018 makes 4.7 bp gross and 2019 makes 7.1 bp, so net is about zero in both years.**
3. **On high-volatility names (C2, daily sigma ≥ 1.8%) the same rule makes 36 bp per trade** (t 6.3, 2.4 trades a day, 8 of 8 years positive; 2018: 8.8 bp). Measured in units of each stock's sigma, the edge is about the same as C1's. In bp it is larger, and costs rise less than the edge does.
4. **Fading no-news opening gaps beyond 3 overnight sigmas (C3)** makes 20 bp to the close, but it is less robust: t 3.0, 2016 is negative, and the top 5% of days carry 138% of the P&L. To 10:30 it makes 10.9 bp gross, which is below its 12.5 bp cost: the opening half hour is expensive.
5. **Holding to the close beats every shorter exit per trade. Stops and take-profit targets hurt.** Edge per hour held is highest over the first 5-15 minutes (20-30 bp/hour on C1), but at 6-10 bp of cost per round trip only long holds clear costs.
6. **What did not work:** the short-horizon setups listed in the brief. Low volume, high VIX, residual to the sector, multi-bucket moves, avoiding the open, order flow and retail imbalance each move the 30-minute edge only from 2 bp to 3-4 bp. None reaches 10 bp at 30 minutes with more than a handful of trades a day. The momentum side (high-volume breaks) is negative.

## Candidates

| candidate | trades/day | gross bp (t) | hit | cost bp | net bp | Sharpe gross / net | years + | top-5%-days share | capped |
|---|---|---|---|---|---|---|---|---|---|
| **C1** overextension fade, exit close | 7.5 | **18.9 (6.9)** | 0.571 | 6.5 | **12.4** | 1.94 / 1.30 | 8/8 | 0.92 | 4.6% |
| C1, at most 10 trades a session | 4.8 | 15.4 (6.1) | 0.565 | 6.6 | 8.7 | 2.24 / 1.28 | 8/8 | 0.89 | 4.4% |
| **C2** = C1 on names with daily sigma ≥ 1.8% | 2.4 | **35.8 (6.3)** | 0.588 | 8.8 | **27.0** | 1.47 / 1.13 | 8/8 | 1.03 | 3.3% |
| C1, exit after 1 hour | 7.5 | 10.6 (8.6) | 0.553 | 9.0 | 1.6 | 2.33 / 0.31 | 8/8 | 0.82 | 4.6% |
| **C3** no-news gap fade, |gap| ≥ 3 sigma, 09:35, exit close | 7.3 | 20.3 (3.0) | 0.553 | 9.4 | 10.9 | 1.09 / 0.63 | 7/8 | 1.38 | 8.8% |
| C3, exit 10:30 | 7.3 | 10.9 (3.8) | 0.545 | 12.5 | -1.6 | 1.20 / -0.19 | 7/8 | 1.38 | 8.8% |
| Walk-forward linear score ≥ 15 bp, exit close (out of sample 2014-2019) | 14.5* | 15.8 (4.1) | - | 6.3 | 9.5 | 1.25 / 0.76 | 6/6 | 1.41 | 6.9% |

All rows except the score row are end-to-end `events.run` backtests. Their signals are rebuilt from bars by `liq.overextension(...)` and `liq.gap_fade(...)`, independently of the event table, and they reproduce the table-based numbers exactly. *The score row trades on 6 of the 8 years, so its trades per day are per out-of-sample session.

**Update 2026-12-13: exits at the close after the MOC cut-off** (rows above unchanged). An exit at the official close needs an MOC order entered before the listing exchange's cut-off (NYSE 15:45 until 2019-03-29, then 15:50; Nasdaq 15:50, 15:55 from 2018-10-29 to 2019-11-03; Arca 15:59; `intraday.calendar.moc_cutoff`). With `events.Spec(close_exit="auto")`, a trade whose entry bucket ends after its name's cut-off exits instead at the 15:55-16:00 VWAP (SPY hedge likewise), costed as a continuous-trading exit; earlier entries keep the MOC exit. Re-run end to end on the v2 bars, 2012-2019, quote-calibrated costs (bar-model net in brackets):

| candidate | close exit | trades/day | late share | gross bp (t) | cost bp | net bp | Sharpe gross / net | years + |
|---|---|---|---|---|---|---|---|---|
| C1 | MOC always (old) | 7.54 | | 17.43 (6.87) | 6.87 | 10.56 (10.95) | 1.81 / 1.10 | 8/8 |
| C1 | auto | 7.54 | 0.48% | 17.41 (6.87) | 6.88 | 10.53 (10.92) | 1.81 / 1.10 | 8/8 |
| C2 | MOC always (old) | 2.45 | | 34.07 (6.26) | 9.10 | 24.97 (25.30) | 1.40 / 1.04 | 8/8 |
| C2 | auto | 2.45 | 0.53% | 34.03 (6.25) | 9.13 | 24.90 (25.23) | 1.40 / 1.04 | 8/8 |
| C3 | MOC always (old) | 7.26 | | 18.98 (2.95) | 9.20 | 9.78 (9.55) | 1.03 / 0.56 | 7/8 |
| C3 | auto | 7.26 | 0% (09:35 entries) | 18.98 (2.95) | 9.20 | 9.78 (9.55) | 1.03 / 0.56 | 7/8 |

Only C1 / C2 triggers in the last minutes before 15:45 are affected (about 1 trade in 200), and they still make about 21 bp (C1) and 48 bp (C2) gross with the 15:55 VWAP exit. The cut-off does not change the reading of the fades.

**By year, gross bp (net)**

| | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| C1 close | 25.7 (18.6) | 26.0 (19.5) | 32.0 (26.1) | 19.0 (11.4) | 24.4 (17.4) | 12.9 (7.3) | 4.7 (-1.4) | 7.1 (1.2) |
| C1 cap 10 | 24.7 | 23.7 | 24.9 | 8.5 | 17.2 | 12.3 | 2.5 | 9.4 |
| C2 | 36.6 | 38.3 | 69.6 | 24.3 | 54.6 | 35.7 | 8.8 | 16.5 |
| C3 close | 23.8 | 30.6 | 49.3 | 22.5 | -1.5 | 24.0 | 14.0 | 7.8 |

**By liquidity group (daily `dv` rank), gross / net bp**

| | top 100 | 100-300 | 300-600 | 600-1000 |
|---|---|---|---|---|
| C1 | 10.8 / 6.4 (930 trades) | 17.0 / 11.9 | 18.7 / 12.7 | 20.8 / 13.2 |
| C2 | 22.0 / 16.3 | 37.7 / 31.0 | 33.1 / 25.3 | 37.9 / 27.7 |
| C3 | 26.2 / 19.2 | 21.9 / 14.1 | 20.6 / 11.7 | 18.5 / 7.6 |

**C1 by time of the decision, gross bp:** 09:50-10:30: 18.9; 10:30-11:30: 20.4; 11:30-12:30: 24.7; 12:30-13:30: 18.4; 13:30-14:30: 12.7; 14:30-15:30: 16.8; after 15:30: 11.8. Every hour block is positive (t 2.3-4.8).

### Definitions

**Move event** (`liq.move_events`; the same logic in `liq.overextension`). It is evaluated at the end of 5-minute bucket k, from 09:50 to 15:45, on full sessions, for universe members.
- `ab3` is the stock's 15-minute log return minus SPY's. `z3` is `ab3` over its time-of-day RMS (same stock and bucket over the previous 60 sessions, `features.slot_profile`).
- An event is a new session record of |z3| ≥ 2.5, or the calibration's own trigger: the first 15-minute move beyond 3 daily sigmas, buckets 3-66.
- Entry is at the VWAP of bucket k+1, so the signal bucket's bid-ask bounce never enters the trade.

**No news.**
- No Benzinga article naming the stock (any number of tickers) published from the previous session's close to the end of bucket k-1. This leaves one bucket of latency.
- No earnings release with `known_best` = d that is known by the decision time: pre-open, the previous evening, or of unknown time, all count as known at the open.

**C1, overextension fade** (`liq.overextension(tot=2.0)`). Let s be the move's sign and sigma the 63-day daily volatility through d-1 (`costs.daily_risk`). Trade when all of these hold:
- `tot_s = s * (r_on + open-to-(k-3) return minus SPY's + |ab3|) / sigma >= 2`. This is the size of the move since the previous close, in the move's direction.
- `s * ret[d-1] > 0`: yesterday moved the same way.
- `s * sum(ret[d-5..d-1]) > 0`: so did the past week.

Fade it (side -s). Only the session's first qualifying event per stock is traded. Exit at the closing auction (`exit="close"`).

**C2** is the same with `min_sd=0.018`. **C1 cap 10** keeps the session's earliest 10 trades.

**C3, no-news gap fade** (`liq.gap_fade(z=3.0, k=0)`).
- Trigger: |r_on| ≥ 3 times the 63-day sigma of `r_on` through d-1, with no article from the previous close to the open and no earnings release known at the open.
- Decided at 09:35 and entered at the 09:35-09:40 VWAP.

### Trials behind each candidate

- **C1** came out of 46 univariate conditions on two base sets and 21 hand rules at 3 exits. A walk-forward linear model (24 features, 2 targets, 8 score thresholds) pointed at the same variables: since-close extension, yesterday's and the week's return in the move direction, and the market moving the same way.
  - Its thresholds are round numbers. The sensitivity grid (tot 1.5/2/2.5/3 x three return conditions, 12 cells) is monotone: from 13 bp (tot ≥ 1.5) to 23-28 bp (tot ≥ 3), with t ≥ 3.9 and every year positive in all 8 cells with return conditions.
  - About 150 trials preceded C1.
- **C2** added one cut on sigma, picked from 3 bins of a C1 table: 1 extra choice out of 10 C1 conditional tables.
- **C3** came from 2 decision buckets x 2 thresholds x 2 exits (8 logged runs) plus 10 quintile tables.
- **The family in total:** 248 logged trials. Diagnostic decile cells add more: 33 features x 10 deciles x 4 exits, logged as one trial per feature.

## How the work is organised

- **Event table.** `liq.build_year(year, cache)` writes, per year, every move event (about 250k a year) with about 60 features known at the decision, plus its outcome under 8 exits: 5 min, 10 min, 15 min, 30 min, 1 h and 2 h, the close and the next open.
  - The outcomes come from `events.simulate`, so they carry the cost model.
  - It also writes the stock's close and VWAP path from the entry bucket onward (`path_c`, `path_v`; events x 78, float32) and the ETFs' close/VWAP arrays.
  - It does the same for opening-gap events.
  - The cache is in the scratch directory under `ix_liq\cache\` (about 1.5 GB). The build takes about 80 s a year.
- **Slicing.** Conditional setups are slices of the table. `liq.evaluate` runs `events.summarise` on a slice and logs it with `events.log_run`. A slice's trades are its first event per stock-session (`liq.first_per_session`).
- **Exits, stops and targets after the fact.** `liq.path_exit(path_c, path_v, side, hedge_c, hedge_v, horizon, stop, target)` marks each trade at every bucket close (hedged, signed).
  - When the mark hits -stop or +target at the end of bucket h, the trade exits at bucket h+1's VWAP; otherwise at `horizon`. This is the same convention as `events.simulate`'s int exits. At the 30-minute horizon it reproduces `simulate`'s gross to 1e-8.
  - `liq.hedge_paths` gives SPY or per-trade sector-ETF hedge paths. The sector ETF is the SPDR with the highest R² on the previous year's 15-minute returns.
  - Costs of path-based exits are approximated by the 1-hour exit's cost (intraday) or the close exit's cost.
- **Cost of slices versus end-to-end runs.** Costs on table slices are slightly low: in `simulate` the SPY-hedge cost is shared by all trades entered in the same bucket, so it depends on what else was in the batch. C1 costs 5.7 bp on the table and 6.5 bp end to end. The table above uses the end-to-end figures.

## What did not work, or only weakly

Base set: the first no-news move of the session with z3 ≥ 2.5. It makes 1.3 bp at 30 minutes (t 14) and 1.7 bp to the close, with about 420 trades a day. The calibration-style trigger (first move beyond 3 daily sigmas) makes 2.2 bp. Decile profiles of 33 features on the base set:

- **Size of the move.**
  - The time-of-day z-score barely matters (decile 1: 1.0 bp, decile 10: 1.6 bp at 30 minutes).
  - The move in daily sigmas or in bp matters more: 0.3-0.5 bp in the bottom decile, about 2.3-2.5 bp in the top. ToD normalisation is right for *finding* events across the day, but the edge scales with the move's absolute size.
  - Multi-bucket moves (30-minute z ≥ 3 together with 15-minute z ≥ 3, low volume): 2.8 bp.
  - Residual to the sector ETF instead of SPY (|zsec| ≥ 4 with a quiet sector): 2.5 bp at 30 minutes. A sector hedge in place of SPY does not raise C1's gross (16.8 bp versus 18.9 bp with SPY).
- **Volume.**
  - On the base set, low-volume moves revert more (lowest decile of 15-minute volume surprise: 2.0 bp, highest: 0.8 bp), as the price-pressure story predicts. That is still only 2 bp.
  - Inside C1 the sign flips: capitulation-volume moves (volume more than 3 times normal) revert most, 24 bp versus 3-13 bp for low volume.
- **Trade size, the J14 toxicity proxy.** The best "switch-off" variable is the move's average trade size over its time-of-day norm (`ts3`). In the top decile the fade earns -0.5 bp to the close, against +1.7 bp for the base set. It is a useful filter, but not a source of edge.
- **Market state (Nagel).**
  - VIX ≥ 20: 1.5 bp at 30 minutes and 2.3 bp to the close on the base set, versus 1.3 and 1.7 overall, with a lower t.
  - High realised SPY volatility today (top decile): about 1.8 bp at 30 minutes and 3.4 bp to the close.
  - Within C1, VIX above 14 and high SPY volatility raise the close edge from about 12 bp to 17-27 bp. This is consistent with Nagel, but the stress days are few.
- **Time of day.** On the base set, the earliest decile of decisions (about 09:50-10:05) makes 2.1-2.4 bp; the afternoon makes 0.5-0.8 bp. Avoiding the first 10 minutes is automatic here: the first possible decision is at 09:50.
- **Stock characteristics.** Less liquid names do better: ranks 600-1000 make 1.7 bp, the top 100 make 0.7 bp, and costs rise in step. Price level does not matter on the base set. High-sigma names make more in bp, which is what C2 uses.
- **Order flow.**
  - Tick-rule signed volume in the first 30 minutes in the move's direction (usable after 10:00): +0.6 bp between extreme deciles.
  - Yesterday's tick-rule imbalance: +0.8 bp. Yesterday's retail imbalance (Boehmer-Jones-Zhang-Zhang): +0.1-0.3 bp.
  - None of these is worth a filter on its own.
- **The opposite case, momentum.** Following high-volume, large-trade breaks (no news): -2.2 bp at 30 minutes, -0.9 bp to the close. Moves against the since-close direction and rebounds after a losing week are also negative to flat. A no-news momentum setup does not exist here.
- **Exits.**
  - On C1, gross by exit: 5 min 2.0 bp, 15 min 5.6, 30 min 7.1, 1 h 10.4, 2 h 11.5, 3 h 15.0, close 18.9.
  - Per hour held: 24, 23, 14, 10, 5.8, 5.0 and 4.5 bp. Edge per unit of time is highest in the first 15 minutes; edge per trade is highest at the close.
  - On the base set, the 15-minute edge already holds most of what the trade makes (2.1 of 2.2 bp at 30 minutes).
- **Stops and targets.** Exits to the close with a stop at 1x or 2x the triggering move and/or a target at 0.5x or 1x the move all lower C1's gross:
  - stop 2x: 16.5 bp;
  - target 1x: 15.6 bp;
  - stop 1x: 12.1 bp;
  - target 0.5x: 11.5 bp.
  
  On the base set a target slightly raises gross (3.4-3.8 bp versus 2.5 bp) but costs an extra intraday round trip. The stopped trades are the ones with the most left to revert.
- **Opening gaps.**
  - No-news gaps make 0.6-2.5 bp at 30 minutes below 3 sigma, 7-12 bp at 3-6 sigma and 33 bp beyond 6 sigma (09:35 entry).
  - Entering 5 minutes later (09:40) loses most of the 30-minute edge (3-6 sigma: -0.8 to 3.9 bp), which leaves little room for execution.
  - Gaps with news beyond 6 sigma *continue*: fading them loses 10-14 bp. That belongs to the news family.

## Look-ahead and other risks checked

- **News filter.** It uses only articles published before the end of bucket k-1. `news_later` is stored as a diagnostic and is never used as a filter. The calibration's same-day look-ahead is quantified above.
- **Earnings.** A release counts only when it is known by the decision time (`known_best` = d, with its time if known; unknown times count as pre-open, which is conservative).
- **Daily data.**
  - sigma, ADV, `ret[d-1]` and the 5-day sum use data through d-1.
  - `r_on` and the official open of d are known after 09:30.
  - Pre-market volume of d (04:00-09:30) is known at the open.
  - Tick-trade features are the previous session's (`known` = d). Same-day `ofi_tick_first30` is used only for decisions at or after 10:00.
- **Universe.** Membership is formed in advance (the monthly universe). One shared-module issue: `events.simulate` and `calibrate._members` drop same-day `ret_suspect` bars. That flag uses d's close, but only for unexplained moves beyond 5x, so the effect is negligible.
- **Bid-ask bounce.** Entry is at the next bucket's VWAP and exit at the closing auction (C1, C2, C3) or at a later bucket's VWAP. C3's signal uses the official open, but the trade enters at the 09:35-09:40 VWAP.
- **Is it real or a few days?**
  - C1 without its 10 best days still makes 13.2 bp.
  - Its median trade makes 15.6 bp (the mean is 18.9); the 1%-winsorised mean is 18.5 bp.
  - Both sides work: longs make 22.5 bp, shorts 13.6 bp.
  - Clustering: 2015-08-24 alone has 545 trades and 2016-01-20 has 106. The median active day has 5 trades and the 95th percentile 24. The 10-a-day cap keeps 15.4 bp gross and the same net Sharpe. Sizing must cap daily exposure.
- **Decay.** C1's gross falls from 24-32 bp in 2012-2016 to 4.7 and 7.1 bp in 2018-2019, and it is about zero net in both years. C2 also weakens (8.8 and 16.5 bp) but stays positive net. This is the main risk. The 2020-2021 pseudo-holdout should decide whether C1 or C2 goes further.
- **Overlap.** C1 is a conditional, intraday-timed version of short-term reversal. Its next-open return is about equal to its close return, so the effect is over by the close. Expect correlation with the daily book's reversal signals and with the end-of-day reversal (another family). Measure the overlap before adding it as a standalone sleeve.
- **Hedge.** SPY at beta 1. The SPY leg helps slightly: unhedged C1 makes 16.4 bp, SPY-hedged 18.9 bp, sector-hedged 16.8 bp. The hedge cost is shared per entry bucket (see above).
- **Capacity.** 3-5% of C1/C2 trades exceed 10% of the entry bucket's dollar volume at $25k (C3: 8.8%).

## Next steps

- **With quotes (true spreads).**
  - Re-cost C3: it enters at 09:35-09:40, when spreads are widest, and the bar estimate may be off in either direction.
  - Check the first-hour C1 entries (35% of C1's trades are decided before 10:30).
  - These are liquidity-*providing* trades. Test passive entry: post at the bid or ask after the trigger and measure fill rates and adverse selection. A passive fill would remove most of the entry half-spread and could make the 1-hour exit (10.6 bp gross) pay.
- **With an LLM news classifier.**
  - "No news" here means no Benzinga article at all. About 20% of moves have an earlier article: classify them as non-informative (analyst rehash, market wraps, lists) or informative, and fade the former.
  - Classify the articles that arrive *after* a no-news move. They mark the trades that lose 9-17 bp, so a fast reaction to them (an exit) is worth studying.
- **As an execution overlay for the daily book.**
  - When the book wants to buy a name in a C1 down-extension state (or sell one in an up-extension), do it then.
  - When it wants to trade the other way, wait for the close.
  - Do the same at the open with C3 gaps.
- **Finalists for the 2020-2021 pseudo-holdout:** C1 (capped at 10 a day) and C2. Watch the 2018-2019 decay.

## Changes to shared modules I would want

1. **`calibrate.news_vs_nonews("nonews")`:** use cumulative article counts up to bucket k-1 instead of the session total (`intra.sum(axis=1)`). The report's 2.7 bp and 3.5 bp overstate the effect; the point-in-time values are 2.2 bp and 2.5 bp.
2. **`events.simulate`:**
   - several exits per call, reusing one signal;
   - a per-trade hedge ETF and beta (sector hedges);
   - optionally the trade's price path, so stops, targets and horizon studies don't need a parallel implementation;
   - a documented option to charge the hedge per trade, so slices of a trade log carry the same cost as an end-to-end run.
3. **`features.slot_profile`:** accept a column subset, so ETF-only profiles don't need my `_etf_prof` workaround.
4. **`Result.trades`:** carry the liquidity rank (or ADV), so the liquidity-group table the brief asks for needs no join.
