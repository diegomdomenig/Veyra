# r2_fc22_profit_crossing__ctrl_sue_fh5

Control on the __fcf_h5 book: the latest EPS SUE for the same names and sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.37 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 49% / -18% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0264 / 2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -2.32 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 5.0% |
| cost-model cost a year | 4.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.19% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.38 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.07 | 0.04 |
| residual Sharpe after momentum and reversal | 0.37 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.39 |
| rank IC x 100 | 0.28 | 0.46 |
| IC t-stat | 0.53 | 0.97 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.13 |
| Sharpe, gross, best-net half-life | 0.42 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.16 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.42 | **0.37** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.07 | 0.04 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.02 | 0.03 | -0.02 | 0.02 | 0.07 | -0.01 | 0.01 | 0.06 | -0.04 | -0.05 | -0.01 | -0.04 | 0.08 | 0.02 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.07 | -0.71% | 0.75% | 6.0% |
| 2 | -0.19 | 0.42 | -0.22% | 0.63% | 5.0% |
| 5 | -0.45 | 0.01 | -0.67% | 0.63% | 5.0% |
| 10 | -0.64 | -0.26 | -1.28% | 0.66% | 5.2% |
| 20 | -0.49 | -0.14 | -1.25% | 0.72% | 5.7% |
| 40 | -0.33 | -0.08 | -0.86% | 0.39% | 3.1% |
| 60 | -0.34 | -0.09 | -0.88% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.38 | -0.78 | -0.60 | 0.16 | 0.04 | -0.14 | -0.10 | 0.07 | -0.52 | -0.06 | -0.24 | -0.48 | -0.70 | -0.44 | 0.39 | -0.01 | 0.18 | -0.50 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | -0.19 | -0.92 | -0.52 | -1.71 | -0.19 | -0.92 |
| 2013 | 1.13 | 1.20 | 0.52 | 2.13 | 1.19 | 1.20 | 0.52 |
| 2014 | 1.38 | -0.25 | -0.97 | -0.73 | -1.72 | -0.25 | -0.97 |
| 2015 | -1.61 | 1.09 | 0.28 | -0.30 | -1.20 | 1.09 | 0.28 |
| 2016 | 2.96 | -1.25 | -1.73 | -1.16 | -1.81 | -1.25 | -1.73 |
| 2017 | -0.27 | 2.79 | 2.16 | 2.28 | 1.45 | 2.79 | 2.16 |
| 2018 | 0.57 | 0.70 | 0.09 | 0.39 | -0.62 | 0.70 | 0.09 |
| 2019 | -1.74 | 2.21 | 1.60 | 1.63 | 0.75 | 2.21 | 1.60 |
| 2020 | -0.75 | 0.79 | 0.34 | -0.43 | -1.06 | 0.79 | 0.34 |
| 2021 | -0.03 | -1.78 | -2.19 | -1.76 | -2.36 | -1.78 | -2.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.42

- Top 1% of name-days: 16% of the gross P&L (49% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.47% against 0.45%).
- Against the market: long side -0.19% a year (Sharpe -0.21), short side 0.65% (Sharpe 0.62; positive = its names lagged the market); long share -43%. Raw: long -0.73%, short 1.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.20% | 0.22 | 0.06 |
| mid | 5% | 0.02% | 0.03 | 0.05 |
| high | 50% | 0.23% | 0.35 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OII@2004-01-02 | OII | 0.127% | 28.0% | 304 |
| RUBI@2014-04-02 | MGNI | -0.092% | -20.2% | 149 |
| AMC@2013-12-18 | AMC | 0.075% | 16.6% | 222 |
| CATS@2017-04-26 | OTRK | -0.068% | -15.1% | 42 |
| MDCA@2004-01-02 | MDCA | -0.063% | -14.0% | 110 |
| PGNX@2004-01-02 | PGNX | 0.063% | 13.9% | 107 |
| SSP@2004-01-02 | SSP | 0.061% | 13.5% | 298 |
| PCRX@2011-02-03 | PCRX | -0.061% | -13.4% | 333 |
| RTRX@2014-01-10 | TVTX | -0.061% | -13.4% | 237 |
| SGMS@2004-01-02 | SGMS | -0.061% | -13.4% | 364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | OII@2004-01-02 | OII | -0.01556 | -41.1% | 0.6400% | 14.1% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | 0.01037 | -44.5% | -0.4614% | -10.2% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.02125 | -19.6% | -0.4161% | -9.2% |  |
| 2020-03-11 | OII@2004-01-02 | OII | -0.01565 | -21.9% | 0.3424% | 7.6% |  |
| 2020-08-17 | OSTK@2004-01-02 | OSTK | 0.01190 | 26.5% | 0.3158% | 7.0% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01807 | 16.8% | 0.3043% | 6.7% |  |
| 2020-05-18 | DK@2006-05-04 | DK | -0.01358 | 21.5% | -0.2923% | -6.5% |  |
| 2020-03-09 | UMPQ@2004-01-02 | UMPQ | 0.01569 | -18.4% | -0.2895% | -6.4% |  |
| 2012-05-17 | PANL@2004-01-02 | PANL | 0.02738 | -10.6% | -0.2890% | -6.4% |  |
| 2016-08-05 | BMY@2004-01-02 | BMY | 0.01803 | -16.0% | -0.2882% | -6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -136% of the gross P&L (53% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.07% against 0.06%).
- Against the market: long side -0.21% a year (Sharpe -0.27), short side 0.27% (Sharpe 0.32; positive = its names lagged the market); long share -336%. Raw: long -1.27%, short 1.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -153% | -0.10% | -0.13 | 0.03 |
| mid | 143% | 0.09% | 0.14 | 0.03 |
| high | 110% | 0.07% | 0.13 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCRX@2011-02-03 | PCRX | -0.067% | -105.4% | 188 |
| MOS@2004-10-25 | MOS | 0.066% | 103.1% | 207 |
| PANL@2004-01-02 | OLED | -0.065% | -102.1% | 207 |
| ATI@2004-01-02 | ATI | -0.060% | -94.7% | 207 |
| VECO@2004-01-02 | VECO | -0.057% | -90.4% | 207 |
| UPWK@2018-10-03 | UPWK | -0.057% | -89.6% | 34 |
| ANR@2005-02-15 | ANR | 0.057% | 89.2% | 43 |
| NVAX@2004-01-02 | NVAX | 0.055% | 86.5% | 84 |
| AMD@2004-01-02 | AMD | 0.054% | 85.1% | 125 |
| SPWRA@2008-09-30 | SPWR | 0.053% | 82.7% | 196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-17 | PANL@2004-01-02 | PANL | 0.04049 | -10.6% | -0.4272% | -67.3% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.02125 | -19.6% | -0.4161% | -65.5% |  |
| 2012-05-17 | GORO@2010-08-30 | GORO | 0.03686 | 8.5% | 0.3129% | 49.3% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01807 | 16.8% | 0.3043% | 47.9% |  |
| 2016-08-05 | BMY@2004-01-02 | BMY | 0.01803 | -16.0% | -0.2882% | -45.4% |  |
| 2020-08-14 | ASPS@2009-08-10 | ASPS | -0.01617 | 16.9% | -0.2735% | -43.1% |  |
| 2020-03-04 | CPS@2013-10-17 | CPS | -0.01495 | 18.0% | -0.2694% | -42.4% |  |
| 2012-05-17 | EDMC@2009-10-02 | EDMC | -0.03726 | -7.2% | 0.2689% | 42.3% |  |
| 2020-05-12 | UPWK@2018-10-03 | UPWK | -0.01570 | 16.9% | -0.2659% | -41.9% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01347 | -19.6% | -0.2642% | -41.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.59 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **69,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
