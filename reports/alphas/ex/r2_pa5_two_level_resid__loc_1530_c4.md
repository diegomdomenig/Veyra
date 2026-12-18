# r2_pa5_two_level_resid__loc_1530_c4

The local leg alone, partial day t included, clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.41 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 15% / 28% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.19 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.24 | 0.10 |
| residual Sharpe after momentum and reversal | 0.63 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.20 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -0.46 | -0.70 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.30 |
| Sharpe, gross, best-net half-life | 0.21 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.42 | **0.63** | 0.07 | -0.16 | 0.12 |
| unsmoothed (h0) | 0.24 | 0.71 | 0.00 | -0.28 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | 0.04 | 0.01 | -0.01 | -0.04 | 0.22 | 0.10 | 0.06 | 0.12 | -0.14 | -0.14 | -0.11 | -0.09 | 0.10 | 0.09 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | 0.24 | -7.70% | 7.99% | 63.4% |
| 2 | -1.89 | 0.16 | -4.27% | 4.37% | 34.7% |
| 5 | -1.57 | 0.04 | -3.38% | 3.22% | 25.5% |
| 10 | -1.12 | 0.19 | -2.32% | 2.47% | 19.6% |
| 20 | -0.53 | 0.42 | -1.06% | 1.65% | 13.1% |
| 40 | -0.65 | 0.17 | -1.23% | 1.30% | 10.3% |
| 60 | -0.48 | 0.21 | -0.89% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.09 | 0.01 | -0.06 | 0.01 | 0.01 | 0.00 | -0.05 | -0.04 | -0.15 | -0.18 | -0.09 | -0.03 | -0.04 | 0.04 | -0.06 | -0.01 | -0.09 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 0.44 | -0.83 | 1.56 | -3.61 | -0.11 | -1.03 |
| 2013 | 0.73 | 0.75 | -0.77 | 2.16 | -4.05 | -1.13 | -2.24 |
| 2014 | -0.19 | -0.71 | -1.82 | -0.34 | -5.18 | -0.93 | -1.66 |
| 2015 | 0.05 | 1.20 | 0.15 | 0.86 | -3.44 | 1.37 | 0.64 |
| 2016 | -0.26 | 0.33 | -0.71 | -0.64 | -4.52 | 0.83 | 0.07 |
| 2017 | 0.01 | 0.42 | -0.66 | 0.97 | -3.68 | 0.79 | -0.00 |
| 2018 | -0.74 | 0.81 | -0.32 | -1.00 | -5.63 | 0.80 | 0.09 |
| 2019 | -0.15 | 0.79 | -0.41 | 1.01 | -3.84 | 0.02 | -0.72 |
| 2020 | -0.41 | 0.55 | -0.03 | -0.80 | -3.03 | 0.08 | -0.40 |
| 2021 | -0.14 | 0.04 | -0.68 | 0.65 | -2.23 | 0.13 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.42

- Top 1% of name-days: 65% of the gross P&L (15% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.79% against 0.84%).
- Against the market: long side 0.87% a year (Sharpe 0.58), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.74%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.57% | 0.54 | 0.27 |
| mid | 35% | 0.30% | 0.25 | 0.33 |
| high | -3% | -0.02% | -0.02 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.117% | 13.9% | 306 |
| ITMN@2004-01-02 |  | -0.097% | -11.5% | 272 |
| MGNX@2013-10-10 | MGNX | 0.061% | 7.2% | 107 |
| SPWRA@2008-09-30 | SPWR | 0.057% | 6.8% | 2076 |
| CASH@2005-01-12 | CASH | 0.048% | 5.7% | 169 |
| CRZO@2004-01-02 |  | 0.047% | 5.5% | 1233 |
| TGI@2004-01-02 | TGI | -0.043% | -5.1% | 1946 |
| PPBI@2004-01-02 | PPBI | 0.041% | 4.9% | 664 |
| AAWW@2006-05-31 | AAWW | 0.041% | 4.8% | 1067 |
| SPR@2006-11-21 | SPR | -0.040% | -4.8% | 2112 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00509 | 170.8% | -0.8692% | -10.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00224 | 230.9% | 0.5169% | 6.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00651 | -49.7% | -0.3234% | -3.8% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00634 | 50.9% | 0.3225% | 3.8% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.00629 | 46.3% | 0.2909% | 3.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00314 | -86.4% | -0.2715% | -3.2% | yes |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00527 | 50.9% | -0.2684% | -3.2% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.00600 | 40.7% | 0.2445% | 2.9% |  |
| 2019-08-01 | AAWW@2006-05-31 | AAWW | -0.00981 | -24.6% | 0.2416% | 2.9% |  |
| 2020-03-20 | SGMS@2004-01-02 | SGMS | -0.00524 | 40.8% | -0.2137% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 114% of the gross P&L (12% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.56% against 0.53%).
- Against the market: long side 0.35% a year (Sharpe 0.19), short side 0.19% (Sharpe 0.10; positive = its names lagged the market); long share 65%. Raw: long 8.23%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.49% | 0.50 | 0.21 |
| mid | 13% | 0.07% | 0.06 | 0.33 |
| high | -5% | -0.03% | -0.02 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.083% | 15.7% | 275 |
| SPWRA@2008-09-30 | SPWR | 0.068% | 12.7% | 2017 |
| SGMS@2004-01-02 | SGMS | 0.068% | 12.7% | 1619 |
| FSLR@2006-11-17 | FSLR | 0.063% | 11.8% | 2100 |
| SSRI@2004-01-02 | SSRM | 0.060% | 11.2% | 1846 |
| LNC@2004-01-02 | LNC | -0.053% | -10.0% | 2500 |
| WFT@2004-01-02 | WFT | -0.052% | -9.7% | 551 |
| UNFI@2004-01-02 | UNFI | 0.050% | 9.4% | 1189 |
| FBHSw@2011-09-16 | FBHS | -0.047% | -8.9% | 1274 |
| FII@2004-01-02 | FHI | -0.046% | -8.6% | 1607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00324 | 87.0% | -0.2823% | -5.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00366 | 64.9% | 0.2371% | 4.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00452 | 50.9% | 0.2302% | 4.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00442 | -49.7% | -0.2194% | -4.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00399 | 53.0% | 0.2115% | 4.0% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | 0.00353 | -58.1% | -0.2050% | -3.9% |  |
| 2021-06-28 | NTLA@2016-05-06 | NTLA | 0.00371 | 50.2% | 0.1862% | 3.5% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00280 | 60.5% | 0.1697% | 3.2% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00325 | 50.6% | -0.1645% | -3.1% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00275 | 59.1% | -0.1626% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.17 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **13,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
