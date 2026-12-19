# r2_pa37_small_vs_large_twin__1530

PA37 with the sum ending at 15:30 of t: the last 4 full sessions plus the partial day (same replica and sd).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.23 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 11% / 34% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 9.7% |
| cost-model cost a year | 4.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.98% / -0.31% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.37 | 0.62 |
| residual Sharpe after momentum and reversal | 0.57 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.51 |
| rank IC x 100 | -0.16 | -0.13 |
| IC t-stat | -0.54 | -0.37 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.91 |
| Sharpe, gross, best-net half-life | 0.44 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.47 | **0.57** | 0.01 | 0.73 | 0.71 |
| unsmoothed (h0) | 0.37 | 0.34 | 0.05 | 0.63 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.45 | 0.35 | -0.05 | -0.03 | -0.03 | 0.32 | -0.57 | -0.31 | 0.01 | -0.38 | 0.10 | 0.14 | -0.10 | 0.07 | -0.00 | 0.53 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.37 | -6.81% | 7.79% | 61.8% |
| 2 | -0.81 | 0.47 | -2.85% | 4.25% | 33.7% |
| 5 | -0.59 | 0.31 | -2.17% | 3.04% | 24.1% |
| 10 | -0.50 | 0.19 | -1.85% | 2.32% | 18.4% |
| 20 | -0.25 | 0.27 | -0.98% | 1.78% | 14.1% |
| 40 | -0.05 | 0.37 | -0.21% | 1.39% | 11.0% |
| 60 | 0.07 | 0.44 | 0.26% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.34 | -0.31 | -0.38 | -0.23 | -0.24 | -0.22 | -0.40 | -0.35 | -0.23 | 0.00 | -0.04 | 0.10 | 0.05 | -0.10 | -0.24 | -0.19 | -0.05 | 0.19 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.22 | 0.05 | -1.04 | 0.25 | -1.82 | 0.11 | -0.25 |
| 2023 | -0.10 | 1.13 | -0.50 | 0.59 | -2.56 | 0.81 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.47

- Top 1% of name-days: 141% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.79% against 1.64%).
- Against the market: long side 0.92% a year (Sharpe 0.38), short side 0.71% (Sharpe 0.32; positive = its names lagged the market); long share 56%. Raw: long 1.86%, short -0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.64% | -0.28 | 0.65 |
| mid | 137% | 2.25% | 1.26 | 0.35 |
| high | 2% | 0.03% | 0.65 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 0.296% | 18.0% | 61 |
| RXDX@2021-03-12 | RXDX | 0.269% | 16.4% | 67 |
| SNTA@2007-02-06 | MDGL | 0.194% | 11.8% | 233 |
| RYTM@2017-10-05 | RYTM | -0.193% | -11.7% | 404 |
| BBIO@2019-06-27 | BBIO | 0.175% | 10.7% | 295 |
| TWST@2018-10-31 | TWST | -0.166% | -10.1% | 355 |
| EVA@2015-04-29 | EVA | -0.156% | -9.5% | 347 |
| AUPH@2014-09-02 | AUPH | 0.149% | 9.0% | 369 |
| SPAR@2004-01-02 | SHYF | -0.139% | -8.5% | 501 |
| VPRT@2005-09-30 | CMPR | 0.131% | 8.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00231 | 259.7% | 0.6008% | 18.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00329 | 165.7% | 0.5443% | 16.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00267 | 87.5% | -0.2337% | -7.2% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00080 | 268.1% | 0.2141% | 6.6% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00252 | 69.3% | 0.1749% | 5.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00217 | 68.5% | 0.1487% | 4.6% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00189 | 69.4% | 0.1315% | 4.0% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00219 | 57.7% | 0.1260% | 3.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00099 | 124.8% | 0.1238% | 3.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00152 | -80.4% | -0.1219% | -3.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 67% of the gross P&L (10% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.21% against 1.23%).
- Against the market: long side 0.50% a year (Sharpe 0.22), short side 0.72% (Sharpe 0.33; positive = its names lagged the market); long share 41%. Raw: long 1.43%, short -0.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.28% | -0.12 | 0.66 |
| mid | 123% | 1.52% | 0.92 | 0.34 |
| high | -1% | -0.01% | -0.60 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.282% | 22.9% | 224 |
| RETA@2016-05-26 | RETA | 0.221% | 18.0% | 295 |
| PRVB@2018-07-24 | PRVB | 0.220% | 17.9% | 56 |
| RXDX@2021-03-12 | RXDX | 0.185% | 15.0% | 62 |
| SCSS@2004-01-02 | SNBR | -0.170% | -13.8% | 500 |
| TWST@2018-10-31 | TWST | -0.158% | -12.9% | 350 |
| ARQT@2020-01-31 | ARQT | -0.157% | -12.8% | 247 |
| BBIO@2019-06-27 | BBIO | 0.152% | 12.3% | 281 |
| EBIX@2004-01-02 | EBIX | -0.144% | -11.7% | 433 |
| ENTA@2013-03-21 | ENTA | -0.142% | -11.5% | 499 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00176 | 259.7% | 0.4576% | 18.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00264 | 165.7% | 0.4368% | 17.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00152 | 268.1% | 0.4063% | 16.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00183 | 198.9% | 0.3635% | 14.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00134 | 124.8% | 0.1669% | 6.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00166 | 93.9% | -0.1559% | -6.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00176 | 87.5% | -0.1540% | -6.3% |  |
| 2022-11-08 | UIS@2004-01-02 | UIS | -0.00254 | -48.3% | 0.1226% | 5.0% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00164 | -70.5% | -0.1157% | -4.7% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00154 | -74.6% | 0.1150% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | 0.37 | nan |

## Trials

Trials in this window, every evaluation counted: **6,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
