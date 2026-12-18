# r2_pa5_two_level_resid__1530_c4_exj

__1530_c4 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.54** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.80 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.59 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 16% / -3% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.04% / -0.47% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 1.10 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.81 | 0.54 |
| residual Sharpe after momentum and reversal | 1.80 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.15 |
| rank IC x 100 | -0.14 | -0.15 |
| IC t-stat | -1.03 | -1.00 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.70 |
| Sharpe, gross, best-net half-life | 1.37 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.54 | **1.80** | -0.12 | 0.16 | 0.26 |
| unsmoothed (h0) | 0.81 | 0.84 | -0.04 | 0.17 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.19 | -0.11 | -0.10 | -0.05 | 0.21 | -0.46 | -0.29 | -0.06 | -0.20 | 0.20 | 0.29 | 0.08 | 0.19 | -0.10 | 0.42 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.72 | 0.81 | -6.70% | 7.90% | 62.7% |
| 2 | -1.52 | 0.93 | -2.82% | 4.29% | 34.0% |
| 5 | -0.48 | 1.28 | -0.89% | 3.02% | 23.9% |
| 10 | 0.16 | 1.50 | 0.29% | 2.22% | 17.6% |
| 20 | 0.53 | 1.54 | 0.97% | 1.59% | 12.6% |
| 40 | 0.67 | 1.42 | 1.26% | 1.14% | 9.0% |
| 60 | 0.74 | 1.37 | 1.39% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.13 | -0.09 | -0.11 | -0.04 | -0.03 | 0.04 | 0.06 | 0.02 | 0.12 | 0.23 | 0.04 | 0.14 | 0.09 | 0.04 | -0.04 | 0.04 | -0.03 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.10 | 1.89 | 0.91 | 1.14 | -3.03 | 1.60 | 0.98 |
| 2023 | -0.18 | 1.16 | 0.13 | 0.42 | -4.59 | 1.13 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.54

- Top 1% of name-days: 96% of the gross P&L (16% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 2.89% against 2.81%).
- Against the market: long side 3.48% a year (Sharpe 1.83), short side -0.67% (Sharpe -0.32; positive = its names lagged the market); long share 124%. Raw: long 4.42%, short -1.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.33% | 0.36 | 0.22 |
| mid | 57% | 1.60% | 1.62 | 0.31 |
| high | 32% | 0.89% | 0.78 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SBNY@2004-03-23 |  | -0.196% | -7.0% | 314 |
| SKYW@2004-01-02 | SKYW | -0.157% | -5.6% | 501 |
| SPWRA@2008-09-30 | SPWR | 0.153% | 5.5% | 461 |
| RPD@2015-07-17 | RPD | -0.135% | -4.8% | 501 |
| MARA@2014-07-28 | MARA | 0.123% | 4.4% | 481 |
| NBR@2004-01-02 | NBR | 0.120% | 4.3% | 501 |
| RCL@2004-01-02 | RCL | -0.119% | -4.2% | 501 |
| ATUS@2017-06-22 | ATUS | 0.117% | 4.2% | 231 |
| CUBI@2013-05-16 | CUBI | -0.115% | -4.1% | 501 |
| TNK@2007-12-13 | TNK | 0.114% | 4.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | SBNY@2004-03-23 |  | 0.00337 | -55.0% | -0.1855% | -3.3% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00184 | 69.4% | 0.1279% | 2.3% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00240 | -47.1% | 0.1131% | 2.0% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00297 | 36.8% | 0.1092% | 2.0% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00239 | -43.1% | -0.1028% | -1.8% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00167 | -61.5% | -0.1024% | -1.8% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00202 | 49.2% | -0.0996% | -1.8% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.00250 | -38.5% | 0.0960% | 1.7% |  |
| 2023-06-06 | GIII@2004-01-02 | GIII | -0.00339 | 28.0% | -0.0950% | -1.7% |  |
| 2022-11-08 | NSTG@2013-06-26 | NSTG | 0.00287 | -32.5% | -0.0932% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 140% of the gross P&L (10% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.34% against 1.46%).
- Against the market: long side 3.33% a year (Sharpe 1.66), short side -1.87% (Sharpe -0.88; positive = its names lagged the market); long share 228%. Raw: long 4.26%, short -2.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.43% | -0.46 | 0.21 |
| mid | 60% | 0.88% | 0.79 | 0.31 |
| high | 69% | 1.01% | 0.84 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.163% | -11.2% | 432 |
| PBF@2012-12-13 | PBF | -0.162% | -11.1% | 501 |
| NBR@2004-01-02 | NBR | 0.161% | 11.0% | 368 |
| HLF@2004-12-16 | HLF | -0.154% | -10.6% | 420 |
| W@2014-10-02 | W | 0.148% | 10.2% | 206 |
| ZS@2018-03-16 | ZS | 0.144% | 9.9% | 481 |
| ADPT@2019-06-27 | ADPT | -0.141% | -9.7% | 411 |
| NSTG@2013-06-26 | NSTG | -0.128% | -8.8% | 360 |
| FL@2004-01-02 | FL | 0.123% | 8.4% | 451 |
| ENPH@2012-03-30 | ENPH | -0.121% | -8.3% | 486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00341 | 81.7% | 0.2790% | 9.6% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00337 | -50.6% | -0.1704% | -5.9% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00317 | 49.2% | 0.1559% | 5.4% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00257 | 58.8% | 0.1510% | 5.2% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00268 | -55.0% | -0.1475% | -5.1% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00305 | 44.6% | 0.1362% | 4.7% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.00297 | -37.9% | 0.1126% | 3.9% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | 0.00201 | 55.7% | 0.1118% | 3.9% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00249 | -43.1% | -0.1072% | -3.7% |  |
| 2023-08-03 | UPWK@2018-10-03 | UPWK | 0.00225 | 44.2% | 0.0995% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.07 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **3,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
