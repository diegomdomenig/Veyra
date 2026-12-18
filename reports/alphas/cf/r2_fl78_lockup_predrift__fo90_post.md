# r2_fl78_lockup_predrift__fo90_post

FL78 follow-on lock-up (adapted to members): -1 on X' and the 9 sessions after it = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN; post hoc.

Family FL, catalogue idea FL78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.07 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 30% / 37% |
| rank IC (1 session ahead), mean | -0.0083 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0094 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 2.85% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 3.94% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.91 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.43 |
| residual Sharpe after momentum and reversal | 1.07 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.86 |
| rank IC x 100 | -0.83 | -0.46 |
| IC t-stat | -1.43 | -0.96 |
| P&L t-stat, gross, unsmoothed | 0.67 | 0.66 |
| Sharpe, gross, best-net half-life | 1.02 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.78 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.02 | **1.07** | -0.08 | -0.07 | 0.02 |
| unsmoothed (h0) | 0.43 | 0.48 | -0.25 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.25 | -0.05 | -0.03 | -0.16 | -0.09 | 0.05 | -0.01 | 0.04 | 0.14 | 0.22 | 0.29 | 0.26 | -0.15 | 0.20 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.43 | -0.56% | 3.85% | 30.6% |
| 2 | 0.22 | 0.59 | 1.53% | 2.31% | 18.4% |
| 5 | 0.18 | 0.49 | 1.07% | 1.57% | 12.4% |
| 10 | 0.22 | 0.49 | 1.12% | 1.11% | 8.8% |
| 20 | 0.39 | 0.64 | 1.68% | 0.79% | 6.3% |
| 40 | 0.54 | 0.77 | 2.06% | 0.62% | 4.9% |
| 60 | 0.80 | 1.02 | 2.85% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.83 | -1.26 | -1.30 | -0.66 | -0.74 | -0.12 | -0.06 | -0.22 | -0.05 | -0.36 | -0.14 | -0.06 | -0.34 | -0.24 | -0.34 | -0.69 | -0.72 | -0.81 | -1.34 | -1.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.15 | 1.21 | 0.93 | 0.33 | -0.14 | 1.21 | 0.93 |
| 2023 | -0.51 | 0.92 | 0.73 | 0.56 | 0.02 | 0.92 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.02

- Top 1% of name-days: 31% of the gross P&L (30% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.02% against 3.65%).
- Against the market: long side -0.34% a year (Sharpe -0.14), short side 3.94% (Sharpe 0.84; positive = its names lagged the market); long share -9%. Raw: long 0.56%, short 3.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.20% | 0.52 | 0.36 |
| mid | 66% | 2.41% | 0.97 | 0.36 |
| high | 1% | 0.04% | 0.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BDE@2010-06-11 | CLAR | 1.110% | 30.4% | 356 |
| ROIV@2021-10-01 | ROIV | -0.828% | -22.7% | 249 |
| EVA@2015-04-29 | EVA | 0.713% | 19.5% | 378 |
| RNA@2020-06-12 | RNA | 0.592% | 16.2% | 210 |
| AAOI@2013-09-26 | AAOI | -0.476% | -13.0% | 82 |
| RVMD@2020-02-13 | RVMD | -0.417% | -11.4% | 312 |
| PLRX@2020-06-03 | PLRX | 0.353% | 9.7% | 187 |
| IDYA@2019-05-23 | IDYA | -0.345% | -9.5% | 125 |
| VERV@2021-06-17 | VERV | 0.343% | 9.4% | 333 |
| XM@2021-01-28 |  | 0.320% | 8.8% | 355 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-06 | ROIV@2021-10-01 | ROIV | -0.05858 | 13.6% | -0.7988% | -11.0% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00868 | -67.2% | 0.5830% | 8.0% |  |
| 2022-11-07 | VERV@2021-06-17 | VERV | -0.01880 | -30.5% | 0.5733% | 7.9% |  |
| 2023-03-30 | RNA@2020-06-12 | RNA | -0.02898 | -16.8% | 0.4878% | 6.7% |  |
| 2022-08-26 | BDE@2010-06-11 | CLAR | -0.02615 | -17.4% | 0.4544% | 6.3% |  |
| 2023-01-05 | ROIV@2021-10-01 | ROIV | -0.05894 | 7.7% | -0.4522% | -6.2% |  |
| 2022-08-29 | BDE@2010-06-11 | CLAR | -0.02851 | -15.8% | 0.4501% | 6.2% |  |
| 2023-01-12 | HSAC@2019-06-21 | IMVT | -0.04835 | 9.2% | -0.4441% | -6.1% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00631 | 69.7% | -0.4398% | -6.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00513 | -83.1% | 0.4260% | 5.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 113% of the gross P&L (54% of the absolute contributions); top 10 names: 134%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 3.10% against 3.54%).
- Against the market: long side -2.14% a year (Sharpe -0.48), short side 5.73% (Sharpe 0.60; positive = its names lagged the market); long share -60%. Raw: long -1.55%, short 5.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.61% | 0.12 | 0.33 |
| mid | 111% | 3.94% | 0.59 | 0.36 |
| high | -28% | -1.01% | -0.24 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BDE@2010-06-11 | CLAR | 3.794% | 107.1% | 352 |
| TWST@2018-10-31 | TWST | -1.807% | -51.0% | 497 |
| ZNTL@2020-04-03 | ZNTL | 1.593% | 45.0% | 476 |
| AFRM@2021-01-13 | AFRM | 1.462% | 41.2% | 496 |
| ROIV@2021-10-01 | ROIV | -1.371% | -38.7% | 247 |
| EGHT@2004-01-02 | EGHT | 1.092% | 30.8% | 145 |
| TLRY@2018-07-19 | TLRY | 0.951% | 26.8% | 83 |
| SI@2019-11-07 | SI | -0.925% | -26.1% | 312 |
| U@2020-09-18 | U | -0.921% | -26.0% | 497 |
| ESTE@2011-01-26 |  | 0.892% | 25.2% | 353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-03 | ESTE@2011-01-26 | ESTE | -0.39573 | -8.4% | 3.3094% | 47.0% |  |
| 2022-08-26 | BDE@2010-06-11 | CLAR | -0.17038 | -17.4% | 2.9606% | 42.0% |  |
| 2022-08-29 | BDE@2010-06-11 | CLAR | -0.17020 | -15.8% | 2.6865% | 38.1% |  |
| 2022-10-17 | EVA@2015-04-29 | EVA | -0.28026 | 8.9% | -2.4974% | -35.4% |  |
| 2022-10-14 | EVA@2015-04-29 | EVA | -0.27947 | -7.7% | 2.1585% | 30.6% |  |
| 2022-03-25 | TLRY@2018-07-19 | TLRY | -0.08273 | 22.8% | -1.8873% | -26.8% |  |
| 2022-05-13 | TWST@2018-10-31 | TWST | -0.11478 | 16.3% | -1.8682% | -26.5% |  |
| 2023-12-04 | AMC@2013-12-18 | AMC | -0.19658 | 9.2% | -1.8054% | -25.6% |  |
| 2022-11-28 | AXSM@2015-11-19 | AXSM | -0.05515 | 31.5% | -1.7394% | -24.7% |  |
| 2022-04-29 | ZYME@2017-04-28 | ZYME | -0.07378 | 23.2% | -1.7107% | -24.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.18 | -1.01 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **5,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
