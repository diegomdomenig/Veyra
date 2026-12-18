# r2_pa5_two_level_resid__c4

PA5 (lambda 0.5) with clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.21** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.38 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.25 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 11% / 8% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -1.49 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0040 / -1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 13.2% |
| cost-model cost a year | 3.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.99% / -0.92% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.07 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.15 | 0.02 |
| residual Sharpe after momentum and reversal | 1.38 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.09 |
| rank IC x 100 | -0.40 | -0.43 |
| IC t-stat | -1.64 | -1.76 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.02 |
| Sharpe, gross, best-net half-life | 1.09 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.32 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.21 | **1.38** | -0.10 | 0.17 | 0.23 |
| unsmoothed (h0) | 0.15 | 0.14 | -0.06 | 0.18 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.17 | -0.12 | -0.12 | -0.01 | 0.23 | -0.38 | -0.26 | -0.03 | -0.23 | 0.05 | 0.19 | 0.02 | 0.16 | -0.06 | 0.32 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.28 | 0.15 | -7.56% | 7.59% | 60.2% |
| 2 | -1.85 | 0.61 | -3.38% | 4.24% | 33.6% |
| 5 | -0.79 | 1.03 | -1.45% | 3.10% | 24.6% |
| 10 | -0.17 | 1.21 | -0.32% | 2.38% | 18.9% |
| 20 | 0.11 | 1.09 | 0.20% | 1.66% | 13.2% |
| 40 | -0.42 | 0.33 | -0.85% | 1.26% | 10.0% |
| 60 | -0.00 | 0.63 | -0.00% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.27 | -0.24 | -0.03 | -0.10 | 0.03 | 0.01 | 0.04 | 0.08 | 0.25 | 0.21 | 0.24 | 0.29 | 0.22 | -0.04 | -0.02 | -0.05 | -0.03 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.49 | 1.63 | 0.28 | 0.14 | -4.07 | 1.78 | 0.82 |
| 2023 | -0.31 | 0.76 | -0.65 | 0.18 | -4.53 | 0.34 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.21

- Top 1% of name-days: 98% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.36% against 2.31%).
- Against the market: long side 3.12% a year (Sharpe 1.76), short side -0.84% (Sharpe -0.43; positive = its names lagged the market); long share 137%. Raw: long 4.07%, short -1.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.16% | -0.16 | 0.24 |
| mid | 81% | 1.87% | 1.64 | 0.31 |
| high | 26% | 0.59% | 0.52 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.250% | 10.8% | 282 |
| FCBP@2004-01-02 | PACW | 0.174% | 7.6% | 310 |
| SBNY@2004-03-23 |  | -0.167% | -7.2% | 185 |
| NBR@2004-01-02 | NBR | 0.165% | 7.2% | 414 |
| SPWRA@2008-09-30 | SPWR | 0.165% | 7.2% | 461 |
| OSH@2020-08-06 | OSH | -0.148% | -6.4% | 309 |
| KCAC@2020-08-17 | QS | 0.147% | 6.4% | 416 |
| SKYW@2004-01-02 | SKYW | -0.138% | -6.0% | 414 |
| AFRM@2021-01-13 | AFRM | -0.130% | -5.7% | 157 |
| LNTH@2015-06-25 | LNTH | -0.125% | -5.4% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-06 | FATE@2013-10-01 | FATE | 0.00248 | -61.5% | -0.1525% | -3.3% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.00276 | -55.0% | -0.1519% | -3.3% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00329 | 39.1% | -0.1289% | -2.8% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00258 | 49.2% | -0.1268% | -2.8% |  |
| 2023-05-19 | FL@2004-01-02 | FL | -0.00456 | -27.2% | 0.1241% | 2.7% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.00321 | -38.5% | 0.1233% | 2.7% |  |
| 2023-04-06 | AMC@2013-12-18 | AMC | 0.00569 | 21.0% | 0.1195% | 2.6% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00248 | -47.1% | 0.1166% | 2.5% |  |
| 2023-05-02 | CHGG@2013-11-13 | CHGG | -0.00229 | -48.4% | 0.1110% | 2.4% |  |
| 2023-11-13 | VERV@2021-06-17 | VERV | 0.00257 | -40.8% | -0.1049% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 818% of the gross P&L (9% of the absolute contributions); top 10 names: -214%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.16% against 0.27%).
- Against the market: long side 2.52% a year (Sharpe 1.32), short side -2.23% (Sharpe -1.05; positive = its names lagged the market); long share 882%. Raw: long 3.45%, short -3.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -245% | -0.67% | -0.74 | 0.22 |
| mid | 18% | 0.05% | 0.05 | 0.31 |
| high | 327% | 0.89% | 0.80 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | -0.198% | -72.7% | 501 |
| SNAP@2017-03-02 | SNAP | -0.173% | -63.4% | 399 |
| NBR@2004-01-02 | NBR | 0.160% | 58.5% | 374 |
| HLF@2004-12-16 | HLF | -0.147% | -53.8% | 441 |
| ALLY@2014-04-10 | ALLY | 0.119% | 43.5% | 501 |
| HE@2004-01-02 | HE | -0.118% | -43.4% | 378 |
| MTDR@2012-02-02 | MTDR | 0.118% | 43.1% | 458 |
| PACB@2010-10-27 | PACB | -0.117% | -42.7% | 390 |
| APPY@2007-08-28 | RIOT | -0.114% | -41.6% | 268 |
| PAGS@2018-01-24 | PAGS | -0.113% | -41.4% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00281 | 81.7% | 0.2300% | 42.4% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | -0.00451 | 33.8% | -0.1526% | -28.1% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00288 | -50.6% | -0.1460% | -26.9% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.00282 | -47.1% | 0.1327% | 24.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00131 | 92.9% | 0.1221% | 22.5% |  |
| 2023-08-03 | UPWK@2018-10-03 | UPWK | 0.00232 | 44.2% | 0.1028% | 18.9% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00297 | -33.8% | -0.1002% | -18.5% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.00238 | -42.0% | -0.1000% | -18.4% |  |
| 2022-11-08 | NSTG@2013-06-26 | NSTG | 0.00258 | -32.5% | -0.0840% | -15.5% |  |
| 2023-08-15 | HE@2004-01-02 | HE | 0.00270 | -31.1% | -0.0840% | -15.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.01 | -0.44 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
