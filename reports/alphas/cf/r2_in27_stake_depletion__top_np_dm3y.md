# r2_in27_stake_depletion__top_np_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; CEO, CFO, COO, president and chair only; numerator: sales without a 10b5-1 flag only; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.24** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.43 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.08 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.78 |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.54 |
| residual Sharpe after momentum and reversal | 1.43 | 1.66 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 1.13 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 0.49 | 0.37 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.78 |
| Sharpe, gross, best-net half-life | 1.24 | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.88 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.24 | **1.43** | -0.09 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.44 | 0.61 | -0.10 | 0.00 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.19 | -0.02 | 0.09 | 0.04 | 0.22 | -0.37 | 0.05 | 0.04 | -0.09 | -0.04 | -0.05 | -0.14 | -0.10 | -0.06 | 0.20 | 0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.44 | -0.15% | 0.42% | 3.3% |
| 2 | -0.01 | 0.50 | -0.02% | 0.35% | 2.8% |
| 5 | 0.14 | 0.64 | 0.16% | 0.33% | 2.6% |
| 10 | 0.22 | 0.70 | 0.25% | 0.32% | 2.5% |
| 20 | 0.35 | 0.83 | 0.41% | 0.31% | 2.4% |
| 40 | 0.60 | 1.07 | 0.70% | 0.30% | 2.4% |
| 60 | 0.78 | 1.24 | 0.92% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.06 | 0.05 | 0.07 | 0.07 | 0.05 | 0.06 | 0.07 | 0.08 | 0.09 | 0.09 | 0.07 | 0.08 | 0.09 | 0.11 | 0.10 | 0.09 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.10 | 0.93 | 0.45 | -0.01 | -0.63 | 0.93 | 0.45 |
| 2023 | 0.21 | 1.53 | 1.10 | 0.88 | 0.35 | 1.53 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.24

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.24% against 1.47%).
- Against the market: long side 1.51% a year (Sharpe 1.71), short side -0.07% (Sharpe -0.08; positive = its names lagged the market); long share 105%. Raw: long 2.43%, short -0.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.06% | 1.14 | 0.31 |
| mid | 51% | 0.75% | 0.94 | 0.33 |
| high | -23% | -0.34% | -0.46 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.169% | 11.5% | 439 |
| NVAX@2004-01-02 | NVAX | -0.145% | -9.9% | 501 |
| KRTX@2019-06-28 | KRTX | 0.114% | 7.8% | 480 |
| NEO@2012-12-10 | NEO | 0.104% | 7.1% | 501 |
| VTYX@2021-10-21 | VTYX | 0.096% | 6.5% | 48 |
| CHRS@2014-11-06 | CHRS | -0.092% | -6.3% | 375 |
| CVNA@2017-04-28 | CVNA | -0.086% | -5.8% | 481 |
| EHTH@2006-10-13 | EHTH | -0.086% | -5.8% | 189 |
| PSNL@2019-06-20 | PSNL | 0.079% | 5.4% | 104 |
| APP@2021-04-15 | APP | -0.079% | -5.4% | 174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00126 | 198.9% | 0.2516% | 8.6% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00152 | 92.9% | 0.1411% | 4.8% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00164 | 71.8% | 0.1181% | 4.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00105 | 81.7% | -0.0858% | -2.9% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00140 | -59.6% | -0.0835% | -2.9% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00103 | -80.6% | 0.0831% | 2.8% | yes |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00032 | 259.7% | -0.0820% | -2.8% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00139 | -54.4% | 0.0755% | 2.6% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00073 | 99.7% | 0.0728% | 2.5% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00122 | 58.8% | 0.0717% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 68% of the gross P&L (10% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.42% against 0.51%).
- Against the market: long side 0.46% a year (Sharpe 0.51), short side 0.07% (Sharpe 0.08; positive = its names lagged the market); long share 87%. Raw: long 1.38%, short -0.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 0.73% | 0.88 | 0.31 |
| mid | 92% | 0.47% | 0.60 | 0.32 |
| high | -135% | -0.69% | -0.94 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.139% | -26.9% | 501 |
| TRHC@2016-09-29 | TRHC | 0.092% | 17.9% | 83 |
| KRTX@2019-06-28 | KRTX | 0.090% | 17.5% | 480 |
| VPRT@2005-09-30 | CMPR | -0.088% | -17.1% | 501 |
| RETA@2016-05-26 |  | 0.087% | 16.9% | 436 |
| SI@2019-11-07 | SI | -0.082% | -16.0% | 314 |
| APPY@2007-08-28 | RIOT | -0.080% | -15.6% | 421 |
| NEO@2012-12-10 | NEO | 0.080% | 15.5% | 501 |
| CELH@2017-05-24 | CELH | 0.080% | 15.5% | 501 |
| CHRS@2014-11-06 | CHRS | -0.073% | -14.3% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00088 | 198.9% | 0.1746% | 17.1% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00097 | 97.0% | -0.0939% | -9.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00112 | 81.7% | -0.0918% | -9.0% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00128 | 71.8% | 0.0916% | 9.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00107 | 82.8% | -0.0885% | -8.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00066 | 118.4% | -0.0785% | -7.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00094 | -83.1% | 0.0781% | 7.6% | yes |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00091 | -80.6% | 0.0737% | 7.2% | yes |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00068 | 99.7% | 0.0676% | 6.6% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00113 | -59.6% | -0.0674% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.29 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **4,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
