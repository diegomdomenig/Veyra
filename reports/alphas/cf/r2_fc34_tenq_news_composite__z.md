# r2_fc34_tenq_news_composite__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.82% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.82 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | 0.55 |
| residual Sharpe after momentum and reversal | 0.76 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.77 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 2.00 | 2.16 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.76 |
| Sharpe, gross, best-net half-life | 0.79 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.76** | 0.15 | 0.03 | 0.18 |
| unsmoothed (h0) | 0.46 | 0.43 | 0.11 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.24 | 0.01 | -0.16 | -0.03 | -0.18 | 0.42 | -0.03 | -0.07 | 0.19 | 0.17 | 0.33 | 0.13 | 0.26 | 0.10 | 0.33 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.46 | -2.37% | 3.67% | 29.1% |
| 2 | -1.22 | -0.37 | -3.67% | 2.31% | 18.3% |
| 5 | -0.73 | -0.02 | -1.65% | 1.34% | 10.7% |
| 10 | -0.13 | 0.46 | -0.23% | 0.83% | 6.6% |
| 20 | 0.25 | 0.71 | 0.43% | 0.57% | 4.5% |
| 40 | 0.21 | 0.60 | 0.39% | 0.45% | 3.6% |
| 60 | 0.42 | 0.79 | 0.72% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.17 | 0.12 | 0.11 | 0.12 | 0.13 | 0.15 | 0.17 | 0.05 | 0.07 | 0.16 | 0.09 | 0.12 | 0.14 | 0.12 | 0.06 | 0.07 | 0.22 | 0.15 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | 0.95 | 0.59 | 1.12 | 0.02 | 0.95 | 0.59 |
| 2023 | 0.20 | 0.61 | 0.20 | -0.33 | -1.59 | 0.61 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -69% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.26% against 1.38%).
- Against the market: long side 0.57% a year (Sharpe 0.53), short side 0.82% (Sharpe 0.62; positive = its names lagged the market); long share 41%. Raw: long 1.45%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.07 | 0.33 |
| mid | 53% | 0.73% | 0.96 | 0.31 |
| high | 51% | 0.71% | 0.69 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.219% | -15.9% | 439 |
| CHRS@2014-11-06 | CHRS | 0.161% | 11.7% | 375 |
| CYTK@2004-04-29 | CYTK | -0.141% | -10.2% | 501 |
| CDLX@2018-02-09 | CDLX | -0.131% | -9.5% | 265 |
| QTRX@2017-12-07 | QTRX | 0.131% | 9.5% | 350 |
| CUTR@2004-03-31 | CUTR | 0.124% | 9.0% | 461 |
| APAT@2004-01-02 | CLFD | 0.121% | 8.8% | 274 |
| MARA@2014-07-28 | MARA | -0.116% | -8.4% | 481 |
| TWST@2018-10-31 | TWST | 0.114% | 8.3% | 501 |
| NVDA@2004-01-02 | NVDA | -0.114% | -8.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00126 | 198.9% | -0.2505% | -9.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00243 | -70.5% | 0.1712% | 6.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00158 | 87.8% | 0.1386% | 5.1% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00142 | 92.9% | 0.1323% | 4.8% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00147 | 82.5% | -0.1214% | -4.4% |  |
| 2022-08-05 | PGNY@2019-10-25 | PGNY | -0.00288 | 38.2% | -0.1101% | -4.0% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00133 | 82.8% | 0.1101% | 4.0% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00233 | 44.6% | 0.1038% | 3.8% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00189 | -53.6% | 0.1013% | 3.7% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | -0.00224 | 43.8% | -0.0982% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -26% of the gross P&L (24% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.77% against 1.53%).
- Against the market: long side 0.61% a year (Sharpe 0.18), short side 0.93% (Sharpe 0.27; positive = its names lagged the market); long share 40%. Raw: long 1.66%, short -0.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.70% | 0.28 | 0.29 |
| mid | 85% | 1.30% | 0.60 | 0.27 |
| high | -31% | -0.47% | -0.23 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.593% | -38.8% | 140 |
| LOVE@2018-06-27 | LOVE | 0.509% | 33.3% | 155 |
| CPAA@2016-09-15 | SMPL | 0.505% | 33.0% | 147 |
| JBL@2004-01-02 | JBL | 0.502% | 32.8% | 147 |
| AIR@2004-01-02 | AIR | -0.487% | -31.8% | 139 |
| CTRN@2005-05-18 | CTRN | 0.467% | 30.5% | 75 |
| BBBY@2004-01-02 | BBBY | 0.462% | 30.2% | 11 |
| FDS@2004-01-02 | FDS | -0.452% | -29.6% | 147 |
| SCHN@2004-01-02 | RDUS | -0.402% | -26.3% | 146 |
| EFX@2004-01-02 | EFX | -0.382% | -25.0% | 160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00499 | 135.8% | -0.6777% | -22.3% |  |
| 2022-10-05 | BBBY@2004-01-02 | BBBY | -0.06601 | -8.6% | 0.5661% | 18.6% |  |
| 2022-04-22 | CTRN@2005-05-18 | CTRN | -0.06758 | -8.1% | 0.5493% | 18.1% |  |
| 2022-10-18 | AZZ@2004-01-02 | AZZ | 0.06885 | 7.4% | 0.5076% | 16.7% |  |
| 2022-07-19 | SLP@2004-03-17 | SLP | -0.07304 | 6.9% | -0.5045% | -16.6% |  |
| 2022-07-25 | SAM@2004-01-02 | SAM | 0.09138 | 5.5% | 0.4997% | 16.4% |  |
| 2022-01-31 | AEHR@2004-01-02 | AEHR | 0.04120 | 12.0% | 0.4960% | 16.3% |  |
| 2022-10-04 | BBBY@2004-01-02 | BBBY | -0.05479 | 9.0% | -0.4940% | -16.2% |  |
| 2022-01-18 | WDFC@2004-01-02 | WDFC | -0.05124 | -9.1% | 0.4638% | 15.3% |  |
| 2022-01-19 | AEHR@2004-01-02 | AEHR | 0.05808 | -7.7% | -0.4447% | -14.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.33 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **6,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
