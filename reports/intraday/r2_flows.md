# Round 2, batch 4: forced flows on known dates (ideas M7-M15, M21)

In-sample 2012-2019 only; nothing from 2020 on was evaluated.
- **Code:** `src/veyra/research/intraday/alphas/r2_flows.py`.
- **Tests:** `tests/test_r2_flows.py`, 11 tests, including the point-in-time checks.
- **Scratch drivers:** `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\r2_flows\` (`m7*.py` ... `m21.py`).
- **Logging:** 143 runs are logged in `runs.parquet` under family `r2_flows`. About 115 are distinct; M9 and M14 were re-run after fixes.

**Conventions.**
- "Gross" is per trade at $25k, after the SPY hedge where one is used.
- t is day-clustered: each event day's mean trade counts as one observation.
- Auction legs pay 1 bp a side, plus the SPY hedge's share. Continuous-trading entries use `CostModel(spread_model="quote")`.
- "Capped" means the $25k trade is above 10% of the smaller auction's dollar volume (for 15:30 entries, the entry bucket's).

## Results first

| candidate | event days / yr | trades / event day | gross bp (t) | cost | net | hit | Sharpe g / n | yrs + | top-5% days | capped |
|---|---|---|---|---|---|---|---|---|---|---|
| **M13A Dividend pay date: long MOC d-1 to MOO d**, top-quintile reinvestment intensity | 153 | 2.8 | **12.5 (8.2)** | 4.0 | **+8.5** | 0.63 | 3.48 / 2.43 | 8/8 | 0.70 | 0.04 |
| M13A same, 3 bp a side | | | 12.5 | 12.0 | +0.5 | | 3.48 / 0.15 | | | |
| M13A' its reversal: short MOO d to MOC d (post hoc mirror) | 153 | 2.8 | 10.3 (5.0) | 4.0 | +6.3 | 0.55 | 1.90 / n/a | 8/8 | | 0.04 |
| M13A'' round trip (both legs, 4 auction sides per name-day) | 203 | 4.2 | 11.4 (9.0) per leg | 4.0 | +7.4 | 0.59 | 3.53 / 2.32 | 8/8 | 0.64 | 0.04 |
| **M9a S&P 500 deletions: sell 15:30 to MOC on the trade day** | 8 | 1.2 | **40.7 (3.7)** | 7.2 | +33.5 | 0.75 | 1.26 / 1.08 | 6/8 | 1.34 | 0.00 |
| M9c' S&P announcement morning, **fade** MOO to MOC (sign flipped after the test): additions | 14 | 1.2 | 39.4 (2.3) | 4.0 | +35.4 | 0.58 | 0.97 / n/a | 7/8 | | 0.07 |
| M9c' same, deletions that keep trading | 8 | 1.3 | 79.3 (3.1) | 4.0 | +75.3 | 0.61 | 0.94 / n/a | 7/8 | | 0.12 |
| **M10 Leveraged-ETF residual**: top-decile gearing x return, residual ≥ 1.5σ, ETF 15:30 to MOC, SPY-hedged | 71 | 1.5 | 3.1 (2.8) | 3.4 | -0.3 | 0.53 | 0.97 / -0.09 | 6/8 | 2.45 | 0 |
| M10 same, unhedged (includes SPY big-day momentum) | 71 | 1.5 | 5.3 (3.2) | 1.9 | +3.4 | 0.55 | 1.09 / 0.70 | 7/8 | 2.07 | 0 |
| **M11 Vol-control clock**: SPY 15:30 to MOC on the side of the exposure change (EWMA 0.94, lag 2), top decile | 30 | 1.0 | 2.9 (2.1) | 1.5 | +1.5 | 0.56 | 0.75 / 0.38 | 6/8 | 2.75 | 0 |
| M11 second leg, reverse overnight MOC to MOO (lag 2 only, see risks) | 30 | 1.0 | 12.4 (4.0) | 2.0 | +10.4 | 0.59 | 1.40 / 1.18 | 8/8 | 1.70 | 0 |

How to read the table:
- Sharpe is that of the daily P&L sum over all sessions. "n/a": not computed for sign-flipped rows (the fade rows are the logged follow legs, sign-flipped).
- Hit is the share of trades with positive gross.
- The t-stats on the M9 rows rest on 65-115 independent event days. M13A has 1,227.

### By year (gross bp)

| candidate | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| M13A pay date, overnight | 21.9 | 20.7 | 12.3 | 16.8 | 14.2 | 8.3 | 5.0 | 3.5 |
| M13A' intraday reversal (short) | 2.6 | 7.0 | 14.1 | 15.0 | 14.5 | 15.4 | 11.1 | 5.3 |
| M9a deletions 15:30 to MOC | -4.2 | -13.4 | 22.7 | 31.4 | 156.7 | 42.8 | 28.9 | 74.5 |
| M9c' fade, additions | 2.3 | -33.4 | 34.4 | 57.9 | 46.3 | 64.0 | 64.5 | 32.2 |
| M9c' fade, deletions | 46.1 | 17.7 | 181.2 | -63.1 | 312.1 | 45.9 | 12.5 | 170.6 |
| M10 hedged | 3.5 | 6.3 | 0.2 | 4.9 | 11.0 | 5.0 | -2.1 | -2.2 |
| M11 15:30 to MOC | 3.9 | 1.4 | 9.7 | 1.9 | -3.9 | 5.0 | 5.1 | -0.8 |
| M11 overnight | 8.8 | 1.6 | 6.5 | 47.8 | 24.5 | 4.0 | 12.5 | 5.3 |

### Verdicts against the pre-registered kill rules

| idea | kill rule | result | verdict |
|---|---|---|---|
| **M13** dividend pay date | every leg below 3 bp | A: 12.5 bp (t 8.2); C: wrong sign; B: 8.6 bp but mostly turn of month | **pass (A)**, best of the batch |
| **M9** index changes | \|t\| below 2 on additions | (b) on additions, MOC to MOO: t = -2.5, but the *wrong sign* (continuation, -15 bp). (a) additions: -5 bp. (c) with the flow: wrong sign (-39 bp, t -2.3) | **killed as specified**. Two leads survive: deletions 15:30 to MOC (+40.7, t 3.7) and the fade of the announcement morning (post hoc) |
| M9 Russell day (market-cap proxy) | (same) | (a) 15.3 bp (t 1.8, 8 event days); (b) 8.4 (t 1.1) | weak; no power |
| **M7** S&P share true-up | first-stage rank corr < 0.05, or (b) < 5 bp | first stage **0.135 (t 10.4)**; (b) MOC to MOO 2.0 bp | (b) **killed**. The first stage feeds the forecaster. (a) front-run 16-22 bp is within placebo noise |
| **M10** leveraged ETF residual | no dose-response across gearing terciles | -0.9 / 1.2 / 3.7 bp by within-ETF tercile; across ETFs GDX 13, XBI 13, XLE -5 | **pass**, but 3 bp gross does not cover cost |
| **M11** vol-control clock | t < 2 after controlling for the same-day move | alpha 3.2 bp (t 2.3) in a regression with the big-day term; 4.6 bp (t 3.1) without big days | **pass**, small |
| M14 SPY overnight inventory | below 2x unconditional, or t < 2 | 7.7 bp = 2.2x unconditional (3.5), but t 1.6 (09:35 exit: 9.6, t 2.0) | **killed**. Going long after a late *rally* (top decile) earns more, +11.2 bp (t 2.4), so this is an overnight premium after volatile days, not dealer inventory |
| M12 signed month-end rebalance | t < 2 | -0.3 bp (t -0.3) | **killed** |
| M8 SPLV / SPHB reconstitution | replication R² < 0.95, or (b) < 10 bp | R² 0.978 / 0.988; (b) -0.3 / +2.9 bp | **killed** on (b) |
| M15 quarter-end marking | t < 2 | short MOC to MOO 1.3 bp (t 0.5) | **killed**. The mark-up itself shows (below) |
| M21 expiry pin | expiry minus placebo < 3 bp | -0.5 vs -0.4 bp | **killed** |

## Reading

**1. The dividend pay date (M13A) is the surprise of the batch.**
- **The trade:** on the night before a stock's dividend pay date, names with high reinvestment intensity rise into the opening auction. Intensity is yield x market cap / ADV, times the retail share.
  - The overnight gain is 12.5 bp over SPY (median 13 bp, hit 64%).
  - About 80% of it reverses by the close (-10.3 bp, t -5.0).
  - The pattern is a temporary buying imbalance at the open, which is what dividend-reinvestment (DRIP) plan purchases and retail reinvestment of the cash would produce.
- **Checks:**
  - **Placebo:** the same names a week earlier make 0.8 bp, and the other 80% of payers make 0.6 bp.
  - **Turn of month:** pay dates on the first session of a month make 9.5 bp, other days 13.3 bp.
  - **Same-night control:** the excess over high-yield names that are not paying is +14.2 bp (t 8.3, 1,227 nights).
  - **Data:** prices are raw, no dividend is booked on the pay date, and the daily open gives the same result.
  - **Dose-response in yield:** by quartile, 4.9, 8.3, 13.3 and 27.8 bp.
  - **Liquidity:** strongest in the top 100 names, 19.4 bp (101-300 by dollar volume: 8.0, 301-600: 12.9, 601+: 6.8).
  - **Independence from the tug of war:** 12 of 3,440 trades are shared, the P&L correlation is -0.06, and it works in every tug-of-war quartile.
- **The worry is decay:** 22 bp in 2012-13, 3.5-5 bp in 2018-19. The retail-share weighting adds little (11.7 bp without it).
- **One explanation that fits:** brokers moved to commission-free fractional reinvestment, which spreads the purchases out.

**2. S&P 500 changes: the pressure is in the announcement gap and in deletions at the close, not in an overnight reversal after the trade.**
- **Trade day confirmed:** the trade-day closing auction is about 15x its usual size (median ratio), so `trade_day` is right.
- **Additions** do not reverse overnight after the trade-day close: -15 bp for the reversal trade (t -2.5), so they continue. They also do not drift up 15:30 to MOC (-5 bp). From the announcement-day open to the trade-day close they lose 96 bp against SPY (t -3.8): the +124 bp announcement gap is partly given back.
- **Deletions** that keep trading fall from 15:30 to the trade-day close: +40.7 bp for the sell (t 3.7, hit 75%), in 6 of 8 years.
- Both sides retrace on the announcement morning: fading MOO to MOC makes 39 bp (additions) and 79 bp (deletions). That direction was chosen after the pre-registered follow leg lost, so treat it as a lead for 2020-21.
- **Russell:** we have no membership lists. The market-cap migration proxy is confirmed by closing-auction volume (+1.3 to +2.2 log points over other members on reconstitution day). With 8 event days nothing is significant.

**3. M7 true-up: the flow is real, the return is not tradable as pre-registered.**
- **First stage:** the predicted flow, |share change x market cap / ADV|, ranks abnormal closing-auction volume on the true-up Friday at 0.135 (t 10.4). The top decile is +0.43 log points above normal, the middle about 0.
- **Placebo days:** 0.066 the day before, 0.01 the day after, -0.02 a month earlier. So the share update hits the third-Friday close, as the methodology says (the 5% split and the reference date were not checked directly).
- **The auction price moves *against* the predicted flow:** signed rank correlation -0.03, t -2.1.
- **Returns:**
  - Front-running from the Friday before to the event close makes 16-22 bp (t 1.5-2.2).
  - The same hold shifted by ±10, 20 or 40 sessions ranges from -11 to +10 bp, so this is not separable from noise with 32 events.
  - Liquidity provision MOC to MOO makes 2 bp: killed.

**4. ETF flows (M10, M11) pass their kill rules, but the edge is about 3 bp: features, not strategies.**
- **M10 dose-response:**
  - It is clean: within ETFs by gearing tercile, and across ETFs, with the highest-gearing GDX and XBI making 13 bp.
  - 36% of its trades fall on SPY big-day-momentum days (90% in the same direction). Hedged and without those days it still makes 3.5 bp.
- **M11:** the exposure-change sign earns 3-4 bp in the last half hour, unrelated to big-day momentum (19% of days overlap, P&L correlation -0.01).
  - Its overnight reverse leg (12 bp, t 4.0) appears only with a 2-session lag (2.1 bp at lag 1, about 3.3 at lag 3), and 2015 alone gives 48 bp.
  - It is probably the overnight volatility premium seen in M14, not the clock.

**5. The rest are clean kills.**
- **M12, M15 and M21:** gross within ±2 bp of zero.
- **M8:** the replication passes. The SPLV schedule was confirmed from the data: reference at the end of January, April, July and October, effective on the third Friday of February, May, August and November. Predicted SPLV changes have 2.5x normal auction volume (t 14), against 1.1x under the March/June/September/December alternative. But nothing reverses after the close (-0.3 bp), and SPHB is too small to see.
- **M14:** a volatility effect, not inventory. The sell-off trigger earns 7.7 bp overnight; the mirror (long after a late rally) earns 11.2.

## Side observations (post hoc, not candidates)

- **Quarter-end mark-up (M15):**
  - The names most exposed to their top-5 13F holders rise +11.2 bp close to close on the last session of the quarter (t 2.5).
  - Filers with at most 200 positions: +16.3 bp (t 2.8).
  - Other month-ends: +6.2 bp. So the quarter adds about 5-10 bp.
  - There is no reversal at the next open.
- **Overnight into the ex-date** for high-yield names: +5.6 bp (t 3.2, 8/8 years), including the dividend. This is the known ex-day premium (the price falls by less than the dividend).
- **Quad-witching pin test:** -2.0 bp (t -3.7). Stocks near a $5 strike move *away* from it after 14:00 on quarterly expiries.
- **SPY overnight after volatile days:** unconditional 3.5 bp. After a top-decile late rally +11.2 (t 2.4); after a day of -1.5% or worse +20.9 (t 1.7, 71 nights).

## Closing-flow forecaster inputs

These are signed or unsigned predictors of closing-auction imbalance or size that a forecaster can use:

| signal | known | what it predicts | evidence |
|---|---|---|---|
| S&P 500 change trade day (`sp500_events`, `trade_day`) | from `known` | size (about 15x) and, for deletions, sell pressure into the close | 40.7 bp 15:30 to MOC |
| M7 true-up score \|Δshares x cap / ADV\| (`trueup_table`) | 5 sessions before the quad Friday | size of the true-up auction (rank corr 0.135); sign weakly *against* | t 10.4 / -2.1 |
| SPLV predicted adds and drops (`low_vol_targets`, January/April/July/October reference) | weeks ahead | 2.5x auction volume on the third Friday of February/May/August/November | t 14 |
| Russell migration proxy (`russell_migrations`) | from the rank day | 3.5-9x auction volume on reconstitution day | +1.3-2.2 log |
| Leveraged-ETF gearing x day return (`gearing`) | 15:30 | ETF closing demand with the day's move | 3.7 bp in the top tercile, monotone |
| Vol-control exposure change (`vol_control_exposure`) | at the open | SPY closing demand on the change's side | 3.2 bp, t 2.3 |
| 13F top-holder exposure on quarter-ends (`top_holder_exposure`) | holdings with `known` | mark-up into the quarter-end close | +5-10 bp over other month-ends |

The pay-date flow (M13) is an **opening**-auction predictor for the matching MOO model, not a closing one.

## Risks and look-ahead

**Decision times** (each unit-tested where code makes the choice):
- **S&P changes:** used from `known`, the session after the announcement. Trade-day legs need `known <= trade_day`. Renames are dropped (one security added and deleted on the same day, e.g. DWDP to DD).
- **M7:** share counts are those available by the decision session (`shares_asof`), split-adjusted between the two counts. Market cap and ADV are as of the decision session.
- **M13:** the pay date is used from the declaration date (else the ex-date), and needs `r_known <= dec`. The intensity threshold is a quantile of the previous 252 sessions' events only. The retail share runs through `dec - 2`.
- **ETFs:** prices to 15:30 (to 15:55 for the 15:55 legs). Leveraged dollar volume runs through d-1. Vol-control exposure uses returns through d-lag.
- **M15:** 13F holdings with `known <= quarter-end session`. Before the XML data sets (from 2013-Q2) the text-era holdings are used.
- **M21:** prices to 14:00 only.

**Selection and data:**
- **Hindsight used to identify, not to trade:**
  - `continues` (a deletion still trading 5 sessions later) stands in for the reason S&P's announcement gives (an acquisition). It is look-ahead in form only.
  - The S&P 500 membership used for M8 is reconstructed from the later changes table, plus a market-cap fill for names that never had an event. Membership is public at the time; only our reconstruction is late.
- **Unrecorded corporate actions:** holds whose stock return exceeds 25% (x √sessions held) are dropped. Three S&P events were hit:
  - the AmSurg/Envision merger exchange (2016-12), +193%;
  - NWS.A, -52% (cause not traced);
  - DWDP's Corteva spin-off on 2019-06-03, -28%.

  The Corteva spin-off is missing from the clean layer (see requests).
- **Post-hoc directions:** the M9c' fade and M13A' were chosen after the pre-registered legs. M10's GDX/XBI concentration is a lever, not a candidate.
- **Power:** M7, M8 and M15 have 32 event days each, the Russell test 8, and M9 65-115. Only M13A (1,227 days), M10 (567) and M11 (238) have reasonable power.

**What could not be verified** (methodology from memory):
- the S&P quarterly share rule (<5% changes accumulated, the reference date): only the timing is confirmed, by volume;
- the SPHB schedule (both candidate schedules show about +0.15 log volume);
- the vol-control lag and EWMA decay (lags 1, 2 and max-EWMA were all tried);
- leveraged-ETF assets (dollar volume is the proxy);
- the 2017-2019 Russell rank days (`recalled_unverified` in the calendar);
- DRIP execution practice (the pay-date open is inferred from the price pattern).

## Levers

**M13A:**
- The yield dose-response suggests the top yield quartile alone (27.8 bp, about 0.7 a day), or yield-weighted size.
- It needs a decay check on 2020-21 before anything else.
- Trading both legs (MOC long, MOO flip to short, MOC cover) doubles the gross per name-day at 4 auction sides.
- Capacity is the opening auction: 4% of trades are capped at $25k.

**Other candidates:**
- **M9a deletions:** queue the sell at 15:50 instead of 15:30. It needs a check on whether the edge is in the last 10 minutes, and could use a passive limit order.
- **M10 / M11:** use them as forecaster features and as an MOC-versus-15:30 router input, not stand-alone trades (cost 1.5-3.4 bp against 3 bp gross).
- **M7:** pool with the Nasdaq-100 and Russell quarterly share updates for power, and take the reference date from S&P's pro-forma timing.

## Requested changes to shared modules

1. **`auction.evaluate` / `combine`:** a `family` argument. Both hard-code `log_run(family="auction")`, so this batch calls `evaluate(log=False)` and logs itself.
2. **`events` or `auction`:** promote `r2_flows.hold_log` (auction-to-auction holds of any length, any entry and exit auction, per-batch SPY hedge, artefact filter) to a shared helper. Several families need multi-day auction holds.
3. **`_auction_data`:** add `split`, `div`, company `mcap`, `shares_out` and `retail_volume_share`, so families stop reading the panel file and the fundamentals cache (`r2_flows.panel_slice` / `fund_slice`).
4. **A shared calendar:** promote `r2_flows.calendar` (opex with the holiday shift, quad, month/quarter end, last two sessions, MSCI, Russell, S&P change days, last session of the week). Add the SPLV/SPHB schedule confirmed here.
5. **`bars` / minute data:** add leveraged ETFs (TNA/TZA, NUGT/DUST, LABU/LABD, SOXL/SOXS, FAS/FAZ, TQQQ/SQQQ) and SPLV/SPHB to the ETF set, to time their rebalancing flow within the last half hour.
6. **`index_changes`:** a base S&P 500 constituent list, so membership does not need the market-cap fill; and Russell membership or migration lists if a source can be found.
7. **Clean layer:** the DWDP/Corteva spin-off (2019-06-03, -28% overnight) and the AmSurg/Envision exchange (2016-12, +193%) are unrecorded corporate actions. The S&P changes table also has rename rows: one security added and deleted on the same effective date.
