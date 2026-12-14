# Round 2, batch 1: auction-order engineering (M1-M4)

In-sample 2012-2019 only; nothing from 2020 on was loaded. Ideas M1-M4 of `reports/intraday/ideas_round2_mechanics.md`.
- **Code:** `src/veyra/research/intraday/alphas/r2_auction_orders.py`. It holds the auction limit-order fill model, the cut-off detection, the data cache, the signals and an evaluator built on `events.summarise`.
- **Tests:** `tests/test_r2_auction_orders.py`: 12 tests, including one look-ahead test per signal.
- **Scratch drivers:** `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\r2_auction_orders\` (`s_*.py`).
- **Runs:** 60 logged in `runs.parquet` under family `r2_auction_orders` (see "Trials").
- **Conventions:** costs are 1 bp per auction side, with a 3 bp stress. Continuous-trading legs use the quote-calibrated half-spread (`costs.calibrated`), square-root impact and 0.2 bp fees. Each trade is $25k; "capped" means a trade above 10% of the auction's dollar volume. The SPY hedge is sized on each session's net exposure. t is clustered by day.

## Results first

| candidate | trades/day | gross bp (t) | cost | net | hit | Sharpe g / n | yrs + | top-5% days | capped | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| **M1** LOC ladder, k=2, MOC→MOO | 66.9 | 2.82 (6.6) | 3.43 | −0.61 | 0.530 | 1.23 / −0.26 | 7/8 | 1.38 | 0.21 | **killed** (< 3 bp at k=2, borderline) |
| M1, k=1.5 | 132.9 | 2.67 (8.2) | 3.37 | −0.70 | 0.528 | 1.79 / −0.46 | 8/8 | 1.05 | 0.22 | |
| M1, k=3 | 19.5 | 1.93 (2.3) | 3.48 | −1.55 | 0.525 | 0.39 / −0.30 | 7/8 | 3.40 | 0.17 | |
| M1, k=2, exit at the 09:35-10:00 VWAP | 66.9 | 2.06 (4.2) | 9.67 | −7.62 | 0.516 | 0.72 / −2.45 | 7/8 | 2.56 | 0.01 | |
| M1, k=2, exit at the next MOC | 66.9 | −0.43 (0.6) | 3.43 | −3.86 | 0.501 | −0.10 / −0.85 | 3/8 | n/m | 0.02 | |
| M1, k=2, days with \|SPY late z\| ≤ 2 (*ex post*) | 40.7 | 4.80 (6.6) | 3.14 | +1.67 | 0.551 | 2.81 / 0.99 | 8/8 | 0.83 | 0.23 | diagnostic only |
| **M2** LOO ladder, k=2, MOO→MOC | 2.7 | **10.77** (1.7) | 3.16 | +7.62 | 0.534 | 0.81 / 0.57 | 7/8 | 2.24 | 0.02 | **passes** (≥ 4 bp at k=2), but t is weak |
| **M2**, k=2, exit at the 10:00-10:05 VWAP | 2.7 | **11.34 (4.4)** | 6.13 | +5.21 | 0.540 | 1.12 / 0.52 | 7/8 | 1.42 | 0.01 | **candidate** |
| M2, k=2, 10:00 VWAP, top 300 | 2.0 | 12.66 (3.6) | 5.25 | +7.41 | 0.55 | 1.05 / 0.62 | 7/8 | 1.42 | 0.00 | |
| M2, k=1.5, MOC | 5.2 | 4.35 (−0.6) | 2.95 | +1.40 | 0.52 | 0.52 / 0.17 | 6/8 | 3.53 | 0.02 | |
| M2, k=3, MOC | 0.8 | 29.80 (2.1) | 3.51 | +26.29 | 0.56 | 0.88 / 0.78 | 7/8 | 1.89 | 0.02 | |
| M2, third Fridays, top 500, k=2 | 0.22 | 31.1 (1.9) | 3.37 | +27.75 | 0.60 | 1.01 / 0.93 | 6/8 | 1.54 | 0.00 | small sample |
| **M3** footprint, leg B: fade from the print to the MOO | 7.9 | 1.64 (**−0.2**) | 2.69 | −1.05 | 0.52 | 0.31 / −0.20 | 5/8 | 6.63 | 0.20 | **killed** (< 3 bp) |
| M3, leg A: ride from t0+2 to the MOC | 7.9 | 1.66 (1.1) | 5.86 | −4.20 | 0.53 | 1.08 / −2.78 | 6/8 | 1.85 | 0.01 | |
| **M4** delayed NYSE open (no news), fade to the MOC | 8.7 | 9.63 (0.8) | 9.10 | +0.52 | 0.53 | 0.66 / 0.04 | 6/8 | 2.53 | 0.02 | **killed** (excess over matched opens −1.7 bp, t −0.3) |
| M4 control: on-time NYSE opens, fade | 37.3 | 1.84 (0.5) | 7.50 | −5.66 | 0.52 | 0.39 / −1.22 | 5/8 | 5.41 | 0.01 | |
| M4 mirror: delayed open with news, follow | 2.3 | 7.50 (3.5) | 9.04 | −1.54 | 0.51 | 0.67 / −0.14 | 6/8 | 2.94 | 0.01 | lead: +5.8 bp over matched opens (t 2.5) |

Notes on the table:
- "Gross" is the mean per trade; t is the mean of the daily mean trade. When a few days carry many trades, the two can disagree in sign (M2 k=1.5, M3 leg B).
- A top-5%-days share above 1 means the best 5% of days carry more than the total P&L.

### 3 bp-a-side stress (auction legs)

| candidate | net at 1 bp | net at 3 bp |
|---|---|---|
| M1 k=2 | −0.61 | −7.47 |
| M2 k=2, MOC | +7.62 | +1.30 |
| M3 leg B | −1.05 | −6.42 |

### Gross bp by year

| candidate | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| M1 k=2 MOO | 4.2 | 1.6 | 4.9 | −0.4 | 2.9 | 5.9 | 1.9 | 3.0 |
| M1 k=2, \|SPY late z\| ≤ 2 (ex post) | 3.6 | 2.4 | 5.5 | 5.1 | 4.2 | 6.0 | 5.4 | 6.1 |
| M2 k=2 MOC | 13.5 | 11.5 | 4.1 | 32.0 | 14.8 | 9.6 | 9.4 | **−13.9** |
| M2 k=2 10:00 VWAP | 7.0 | 12.5 | 12.5 | 34.5 | −1.1 | 2.7 | 15.0 | 4.0 |
| M3 leg B | 2.2 | −4.8 | 7.3 | 0.1 | −5.2 | −0.1 | 8.3 | 3.9 |
| M4 delayed fade | 20.0 | 20.4 | 8.1 | 16.3 | −9.8 | 5.5 | 9.9 | −1.8 |
| M4 news follow (mirror) | −2.5 | 2.2 | 6.4 | 15.4 | 18.3 | 17.8 | 9.2 | −3.1 |

### Gross bp by liquidity group

Groups are the rank of 21-day dollar volume among members.

| candidate | top 100 | 101-300 | 301-600 | 601+ | capped / within the cap |
|---|---|---|---|---|---|
| M1 k=2 | 2.2 | 2.0 | 3.8 | 2.7 | 3.2 / 2.7 |
| M2 k=2 MOC | 12.2 | 12.6 | 1.4 | 18.8 | 58 (110 trades) / 9.8 |
| M2 k=2 10:00 VWAP | 12.9 | 12.0 | 2.6 | 20.6 | −3.8 / 11.5 |
| M3 leg B | 7.2 | 4.3 | −0.7 | 1.3 | 4.9 / 0.8 |
| M4 delayed fade | 17.3 | 14.7 | 11.4 | 3.3 | 19.8 / 9.5 |
| M4 news follow | −12.9 | −7.3 | 11.7 | 17.7 | |

### Overlap and correlation with existing candidates

Correlations are of daily gross P&L; overlap is the share of this book's (session, name) pairs also traded by the other.

- **Correlation with the tug of war, composite and close dislocation** (1%, both legs): within ±0.10 for every M1, M3 and M4 book.
- **M2** is −0.15 to −0.19 against the composite. The composite's intraday leg fades the same open dislocations from the other side.
- **Correlation with the overnight leg alone:** at most 0.10 (M1 against the composite's overnight leg).
- **Close seasonality:** −0.03 to +0.09. This uses a proxy, not `eod.cs_full`: the 5% tails of the 40-day mean of the abnormal 15:30-to-close return, built from the auction dataset. The real candidate needs the daily panel, which also holds 2020-21.
- **Name-day overlap** with the tug of war, composite and dislocation books: 2-6% for every candidate. The ladders select names by the auction state of the day, not by a persistent trait.

## The infrastructure

**Fill model** (`auction_fill`, `limit_price`).
- **Limits:** a buy LOC/LOO is placed at P0·exp(−k·s), rounded down to the tick; a sell at P0·exp(+k·s), rounded up.
- **Fill rule:** an order fills in full at the auction print only if the print is at least one tick beyond the limit. A print exactly at the limit (a possible partial fill) or a missing print is no fill.
- **Float32 tolerance:** prices are stored as float32, so "one tick beyond" is tested as "more than half a tick beyond". A first version used a tolerance of 1e-6 ticks and silently dropped sells exactly one tick through the limit. It was caught by a unit test; the M1/M2 runs were redone, which moved M1 k=2 from 2.72 to 2.82 bp.
- **Auction prints:** M1 needs a closing print from the listing exchange's cross (`close_auction_source` = print or official). M2 needs a true opening print (`oa_ok`).

**Imbalance-publication minute** (the `spike_table` and `CUTOFFS` regimes).
- **Method:** for each session and listing exchange, the mean per-name share of 15:40-15:58 volume in each minute, and the minute where it jumps most against the previous minute. The mean absolute return gives the same answer.

| exchange | regime | jump at the publication minute |
|---|---|---|
| NYSE | 15:45 to 2019-03-29; **15:50 from 2019-04-01** | 1.8-2.4× in 2012-16; 1.3-1.8× in 2017-19 |
| Nasdaq | 15:50 to 2018-10-26; **15:55 from 2018-10-29**; 15:50 again from 2019-11-04 | 2.0-2.8× |

- **This differs from the spec's "June 2019 for both".**
  - Nasdaq moved in October 2018.
  - NYSE moved in April 2019 (noisy over 2019-03-29 to 04-12).
  - From November 2019 the Nasdaq spike is back at 15:50. This is most likely the early imbalance publication; the MOC/LOC cut-off probably stayed at 15:55.
- **How M1 uses it:** M1 treats the publication minute as the cut-off and places orders one minute before it. Where the real cut-off is later (Nasdaq from November 2019), that is merely conservative.
- **NYSE's 15:45 spike was weak in 2017-09 to 2017-12 and 2018-05 to 2018-08.** In those months 15:45 and 15:50 look alike; the rule above keeps 15:45. Early closes are excluded.

**Data cache** (`build()`, `data/research/intraday/r2_auction_orders/`, 2.5 GB, about 5 minutes).
- **Source:** merged minute bars (REST first, then flat files, as in `flat.month_bars`) for July 2011 to December 2019. Each month is reduced to one row per security and session.
- **Fields:**
  - the last trade and volume of each minute from 15:30 to 15:59;
  - the clean minute price and volume of each minute from 09:30 to 09:50;
  - the 09:20-09:26 pre-market VWAP;
  - SPY's rows;
  - listing exchange, auction print times and the close-print source from `trades.scan()`.
- **Derived (`build_b5`, from `bars5`):**
  - the 09:35-10:00 and 10:00-10:05 VWAPs;
  - the quote-calibrated half-spreads for 09:30, 10:00 and 15:30. These replicate `costs.spread_table(model="quote")` without the daily panel, using `View.dv_rank` as the liquidity rank.

## Definitions and decision times

Every signal has a unit test showing that changing data after its decision time leaves the orders unchanged.

**M1 (`loc_orders`, `loc_fills`, `run_loc`).**
- **Decision time:** one minute before the listing exchange's cut-off.
- **P0** is the last trade at the end of the minute that starts two minutes before the cut-off. It must have a trade in the previous 10 minutes.
- **s** is 1.4826 × the median absolute deviation of log(closing print / P0) over sessions d-60 to d-1, with at least 40 observations. The median s is 19 bp.
- **Exclusions:**
  - earnings due before the next open (`earn[d+1]`; the calendar is public in advance);
  - a Benzinga article (at most two tickers) in the 30 minutes before the decision;
  - non-members, early closes, and listings other than NYSE and Nasdaq.
- **Return:** the closing print to the next opening auction, with splits and dividends. The SPY hedge runs from close to open.
- **Exit variants:**
  - the next session's 09:35-10:00 VWAP (quote half-spread, impact and fees on the exit);
  - the next close.

**M2 (`loo_orders`, `loo_fills`, `run_loo`).**
- **Decision time:** 09:27, before the 09:28 LOO cut-off.
- **P0** is the VWAP of the bars starting 09:20-09:26, with at least 500 shares.
- **s_o** is the robust scale of log(opening print / P0) over d-60 to d-1, with at least 20 observations. The median s_o is 28 bp.
- **Exclusions:** an earnings release since the previous close, and a Benzinga article from 20 minutes before the previous close to 09:25.
- **Coverage:** only about 33 eligible names a day, because the pre-market volume filter binds.
- **Trade:** opening print to the MOC, or to the 10:00-10:05 VWAP. The SPY hedge runs from SPY's opening print.
- **Third-Friday variant:** the top 500 by dollar volume stand in for the S&P 500, for which no constituent history exists locally.

**M3 (`footprint`, `run_footprint`).**
- **Signal:** J = the stock's log return over the minute starting at the publication time t0, minus beta × SPY's (252-session beta).
- **Trigger:** |J| ≥ 3 robust scales (60 sessions) and the minute's volume ≥ 3 × its 20-session median.
- **Decision time:** t0+1.
- **Leg B:** fade from the closing print to the next MOO. Fading the apparent imbalance means trading against it, which imbalance-offsetting orders allow after the cut-off.
- **Leg A:** ride from the last trade at t0+2 to the closing print.

**M4 (`open_events`, `run_open_events`, `matched_excess`).**
- **Selection:** NYSE-listed members whose opening print is at or after 09:32 (`open_auction_time`).
- **Gap:** the residual gap g = (overnight auction return − SPY's) / the 63-session overnight volatility, with |g| ≥ 1.
- **News filter:** no earnings, no article from 20 minutes before the previous close to 09:25, and none from 09:25 to the print.
- **Entry:** the volume-weighted price of the two minutes starting one minute after the print.
- **Exit:** the closing auction. SPY is hedged over the same window.
- **Control:** NYSE on-time opens (print before 09:31) with the same filters and entry rule. Each delayed trade is compared with the mean of its controls in the same session, |g| bin and side (91% matched within the session), else the same year, bin and side.

## Reading

**M1 is killed, narrowly.**
- **Pre-registered result:** at k=2 the ladder fills 67 names a day (the prior was 15-40) for 2.82 bp gross (t 6.6) against a 3 bp threshold.
- **No tail growth:** k=1.5 gives 2.67 bp and k=3 gives 1.93 bp, so the edge does not grow in the tails as expected.
- **The second kill test points the other way.** The edge does not vanish when late-SPY-move days are removed; it rises:

  | \|SPY late move\| (scales) | days | fills | gross bp |
  |---|---|---|---|
  | ≤ 1 | 1,341 | 49k | 5.3 |
  | 1-2 | 448 | 33k | 4.1 |
  | 2-3 | 139 | 26k | 3.3 |
  | > 3 | 64 | 27k | **−3.6** |

  Those 64 days hold 20% of all fills. Correlated fills on a late market move are the drag, as the spec warned. Excluding them is not tradable: the late SPY move is known only at the print, and an LOC fill cannot be undone. A beta hedge does not fix it: 2.89 bp against 2.82.
- **The sell side carries it.** Prints far above P0 revert by 3.4-6.7 bp in every year, 5.4 bp on average. Buys make 0.5 bp, with −7.3 in 2015.
- **Fills against the market's late move make 6.4 bp;** fills with it make 2.1 bp.
- **Almost all of the selection is the continuous move from P0 to the last trade, not the auction dislocation.** The median share of z due to the print-versus-last-trade jump is 0.
  - Where the dislocation is large and in the trade's favour (more than 0.5 scales), fills make 6-14 bp.
  - Where it is against the trade, they lose.
  - A post-hoc ladder placed later, at 15:58 (as imbalance-offsetting orders, P0 = last trade at 15:58), gets closer to the dislocation: 3.64 bp (t 3.8) at k=3. It is still below the J7 "7 bp" of the after-the-fact study.
- **The reversal is overnight only.** The next close gives back all of it (−0.4 bp), and the 09:35-10:00 VWAP exit keeps 2.1 bp.
- **Special days:** quad witching makes 11.4 bp (32 days), in line with the prior. MSCI makes 0.5, Russell 2.7, and plain monthly expiry −8.4.

**M2 passes its pre-registered bar, but it is thin.**
- **Main result:** at k=2, 10.8 bp gross to the close and 11.3 bp to the 10:00-10:05 VWAP (t 4.4, 7/8 years), at 2.7 fills a day.
- **Kill rule:** "below 4 bp at k=2". It passes on either exit.
- **The MOC exit has a weak t (1.7).**
  - 2015 is 32 bp, from the week of 2015-08-24, which carries 19% of the P&L.
  - 2019 is −13.9 bp.
  - Without the August 2015 week: 8.9 bp (t 1.7) to the close and 9.3 bp (t 4.4, gross Sharpe 1.44) to 10:00.
- **The 10:00 exit is the better version.** The reversal of an opening print far from the pre-market VWAP happens in the first half hour; holding to the close adds noise.
- **It is strongest on expiry days:**

  | day | gross bp |
  |---|---|
  | quad witching | 30.3 |
  | monthly expiry | 27.3 |
  | Russell (28 trades) | 58 |
  | other | 9.9 |

  The third-Friday, top-500 variant makes 31 bp, but it is only 444 trades (t 1.9).
- **Liquidity:** the 301-600 group is weak (1.4-2.6 bp). The top 300 make 12-13 bp, so stale pre-market prices outside the top names are not the source.

**M3 is killed.**
- **Leg B makes 1.6 bp per trade with a day-clustered t of −0.2.** The positive mean comes from index days (quad witching 9.2 bp, Russell 18.9 bp, other days −1.0).
- **The thresholds do not rescue it:**

  | trigger | gross bp (t) |
  |---|---|
  | z 2, volume 2× | 2.1 (1.5) |
  | z 3, volume 1× | 1.2 (−0.6) |
  | z 4, volume 3× | 1.7 (−0.1) |
  | z 5, volume 5× | −1.6 (−1.3) |

- **The proxy itself is weak.** The sign of J agrees with the move from t0+2 to the print only 52% of the time (+2.3 bp signed). It agrees with the print-versus-last-trade dislocation 43% of the time.
- **Leg A** (riding to the close) makes 1.7 bp (t 1.1) against 5.9 bp of cost.
- **The one bright spot is the top 100 names:** 7.2 bp on leg B (1,242 trades, post hoc).

**M4 is killed.**
- **Raw result:** delayed opens without news fade by 9.6 bp gross. The edge rises with the gap (|g| 2-3: 17.7 bp; 3-5: 24.2) and with the delay (after 09:40: 37 bp, 342 trades).
- **The matched control erases it.** Matched on-time opens in the same session, gap bin and side fade by 11.3 bp, so the excess is −1.7 bp (t −0.3). Delays cluster on stress days, and the fade is a generic stress-day gap fade (the liq C3 effect), not a delay effect.
- **Frequency:** delays with |g| ≥ 1 fell from 3.5-5k a year (2013-15) to 2.0-2.5k (2017-19), as the spec expected.
- **The mirror survives the control.** Delayed opens with news, followed, make 7.5 bp (t 3.5) and beat matched on-time news opens by 5.8 bp (t 2.5).
  - It is concentrated in names ranked 300 and below (12-18 bp); the top 300 lose.
  - At 9 bp of entry cost it is −1.5 bp net.
  - It is a lead, not a candidate: it is the spec's secondary arm, and it is untested out of sample.

## Risks and checks

- **Look-ahead.**
  - The decision times above are unit-tested.
  - "Earnings tonight" uses the earnings calendar, which is public in advance; the auction family does the same.
  - The late-SPY split and the dislocation split use data from the close and are labelled ex post.
  - Thresholds k ∈ {1.5, 2, 3} are the spec's. The 3-scale and 3× footprint triggers are the spec's.
  - The 500-share pre-market floor and the 10-minute freshness rule for P0 are mine, set before any run.
- **Ties and the fill model.**
  - Partial fills at the limit are excluded, as specified.
  - The model assumes an order beyond the print fills in full at the print. That is the exchanges' priority rule for limit orders priced through the auction price. It ignores the possibility that our order *moves* the print. At $25k this matters where we are more than 10% of the cross; the capped share is 0.21 for M1 and 0.02 for M2.
- **The hedge at the close.** The overnight SPY hedge for M1 and M3 is booked at SPY's closing print. The fills are known only after the cross, so in practice the hedge trades a few minutes into the after-hours session.
- **The 1 bp auction cost is an assumption.** At 3 bp, M1 and M3 are deeply negative and M2 at the MOC keeps +1.3 bp. About 1.4 bp of M1's 3.43 bp cost is the hedge, because fills are one-sided on market-move days.
- **Concentration.**
  - The top-5%-days share is above 1 for M1 at k=2 (1.38), M2 at the MOC (2.24), M3 B (6.6) and M4 (2.5).
  - M2 at 10:00 has 1.42.
  - M1 with late-SPY days removed has 0.83.
- **M2's capacity.** The opening auction is small for many names: the median opening-auction dollar volume is about $0.4M in the auction family's names. Only 2% of M2 trades are capped. The 110 capped trades average 58 bp, and that is in the MOC exit only.

## Levers (where the gross is)

- **M1**
  - **Market-relative fills.** The per-trade edge sits in fills that move against the market and on days without a big late market move (4.8-6.4 bp).
    - An LOC can only use an absolute limit, so making this tradable needs an order that sees the late market move.
    - Imbalance-offsetting orders entered at 15:58-15:59 can: a post-hoc test at 15:58 makes 3.6 bp at k=3.
    - Live NOII data would allow a limit tied to the indicative price. Recording NOII remains the main lever, as the auction and eod families also concluded.
  - **Sell side only:** 5.4 bp, stable in every year. This is post hoc.
  - **Quad witching:** 11 bp.
  - **Netting the hedge.** One-sided fill days cost about 1.4 bp of hedge per trade. Netting against the daily book's MOC flow would remove most of it.
- **M2**
  - **The 10:00 exit.** It has the better t. Its 6.1 bp cost is mostly the 10:00 half-spread and impact, so a passive exit (a limit at the 10:00 mid) or an exit into the next auction would cut it.
  - **Coverage.** A lower pre-market volume floor, or the 09:25-09:27 quote midpoint once quotes are sampled, would add names. Only about 33 names a day are eligible now.
  - **Expiry days** are 3× the normal edge.
- **M4 mirror:** news-driven delayed opens in names ranked 300 and below; to be decided later with quotes for the entry cost.

## Trials

- **Logged:** 60 runs in `runs.parquet` (family `r2_auction_orders`):

  | idea | runs |
  |---|---|
  | M1 | 30 |
  | M2 | 18 |
  | M3 | 8 |
  | M4 | 4 |

- **Repeated after the fill fix:** 17 of the M1/M2 runs were logged before the float32 tie-tolerance fix and repeated after it.
- **Subsets and stresses:** five of the M1 runs are the post-hoc late-ladder and ex-post late-SPY subsets, and two are 3 bp stresses.
- **Independent configurations:** about 30.
- **Not logged** (re-runs with `log_it=False`): the candidates-table re-runs and the M2 robustness subsets (without the August 2015 week).

## Requested shared-module changes

1. **`_auction_data`:** add `listing_exchange`, the opening and closing print times and `close_auction_source` from `trades.scan()`. This module rebuilds them in `_assemble_trades`.
2. **A shared auction limit-order fill model.** `auction_fill` and `limit_price` with the tick grid belong in `costs` or a new `auction_orders` helper, so other families can test LOC/LOO variants of their signals.
3. **A shared imbalance-publication calendar.** The `CUTOFFS` regimes above should be shared. The existing code assumes a 15:50 NYSE cut-off throughout, but NYSE published at 15:45 until 2019-03-29. The 15:45 decision time in `_auction_data` is therefore at the NYSE cut-off, not before it, for 2012 to March 2019. The auction family should check the effect on its overnight-leg signals, which use 5-minute bars to 15:45.
4. **A "closing minutes" product:** the last trade and volume per minute from 15:30 to 15:59 per security and session. `bars5` only has 5-minute buckets and no minute resolution around the cut-off.
5. **A panel-free `costs.spread_table`**, with the liquidity rank passed in. Using it now means loading the daily panel, which holds 2020-21.
6. **`events.summarise`:** report the day-weighted mean next to the per-trade mean. The t-stat uses daily means, and when the two disagree in sign (M2 k=1.5, M3 B) the headline gross is misleading.
7. **`calibrate` and the news helpers:** an arbitrary-window news flag. `news_in_window` here takes per-event windows.
