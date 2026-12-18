# r2_pa1_etf_resid_s__tails

PA1 traded as Avellaneda-Lee bands: in when |s| > 1.25, out when |s| < 0.5.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.69 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.12 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 16% / -5% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.77% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.83 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.84 | 0.68 |
| residual Sharpe after momentum and reversal | 0.69 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.93 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 1.71 | 1.92 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.80 |
| Sharpe, gross, best-net half-life | 0.88 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.33 |
| best-net half-life | 20 | 20 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.02 | **0.69** | 0.01 | 0.36 | 0.33 |
| unsmoothed (h0) | 0.84 | 0.34 | 0.06 | 0.68 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.03 | -0.08 | 0.05 | 0.22 | -0.11 | -0.42 | 0.04 | -0.21 | 0.03 | 0.17 | 0.11 | 0.12 | 0.01 | 0.29 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.84 | -3.33% | 5.90% | 46.8% |
| 2 | -0.09 | 0.98 | -0.25% | 2.70% | 21.4% |
| 5 | 0.18 | 1.02 | 0.42% | 1.73% | 13.7% |
| 10 | 0.28 | 0.99 | 0.58% | 1.23% | 9.8% |
| 20 | 0.29 | 0.88 | 0.56% | 0.91% | 7.3% |
| 40 | 0.22 | 0.72 | 0.42% | 0.72% | 5.7% |
| 60 | 0.15 | 0.61 | 0.30% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.18 | 0.16 | 0.19 | 0.19 | 0.16 | 0.14 | 0.11 | 0.10 | 0.10 | 0.08 | 0.11 | 0.05 | 0.08 | 0.06 | 0.03 | 0.01 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.60 | 1.32 | 2.64 | -0.94 | 2.27 | 1.51 |
| 2013 | -0.08 | -1.68 | -3.24 | -1.17 | -5.06 | -1.35 | -2.33 |
| 2014 | 0.48 | -0.28 | -1.36 | 0.38 | -2.40 | -1.03 | -1.63 |
| 2015 | 0.19 | 0.19 | -0.96 | 1.22 | -1.54 | -0.58 | -1.24 |
| 2016 | 0.35 | 2.01 | 0.95 | 1.26 | -1.40 | 2.64 | 1.89 |
| 2017 | 0.03 | 0.64 | -0.73 | -0.31 | -3.63 | 1.17 | 0.29 |
| 2018 | 0.11 | 0.98 | -0.20 | 1.46 | -1.49 | 0.03 | -0.77 |
| 2019 | -0.24 | 1.09 | 0.05 | -0.80 | -3.43 | 1.47 | 0.76 |
| 2020 | 0.17 | 1.73 | 1.32 | 1.75 | 0.92 | 1.77 | 1.43 |
| 2021 | 0.32 | 1.90 | 1.17 | 1.19 | -0.44 | 1.66 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.02

- Top 1% of name-days: 68% of the gross P&L (16% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.58% against 2.40%).
- Against the market: long side 1.35% a year (Sharpe 1.06), short side 1.06% (Sharpe 0.74; positive = its names lagged the market); long share 56%. Raw: long 9.23%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.71% | 0.66 | 0.33 |
| mid | 36% | 0.86% | 0.76 | 0.33 |
| high | 35% | 0.83% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.103% | -4.3% | 2014 |
| HRTX@2014-01-23 | HRTX | 0.043% | 1.8% | 1590 |
| MAXR@2017-10-10 | MAXR | 0.037% | 1.5% | 744 |
| OSTK@2004-01-02 | OSTK | -0.034% | -1.4% | 2177 |
| ITCI@2014-01-31 | ITCI | -0.034% | -1.4% | 1589 |
| HP@2004-01-02 | HP | 0.031% | 1.3% | 2517 |
| CTMX@2015-10-08 | CTMX | -0.031% | -1.3% | 946 |
| MRTX@2013-07-15 | MRTX | -0.031% | -1.3% | 1087 |
| CLR@2007-05-15 | CLR | -0.030% | -1.2% | 2517 |
| CONN@2004-01-02 | CONN | 0.029% | 1.2% | 1966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00264 | 281.1% | -0.7410% | -3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00210 | 193.5% | -0.4059% | -1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00218 | 109.7% | 0.2396% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00182 | 130.4% | 0.2374% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00209 | 112.2% | -0.2348% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00210 | 108.0% | -0.2273% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00131 | 151.2% | -0.1982% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00144 | 130.0% | 0.1869% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1772% | 0.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00250 | 68.1% | -0.1704% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.12% against 2.82%).
- Against the market: long side 1.72% a year (Sharpe 0.98), short side 1.11% (Sharpe 0.55; positive = its names lagged the market); long share 61%. Raw: long 9.60%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.65% | 0.47 | 0.33 |
| mid | 35% | 0.99% | 0.64 | 0.33 |
| high | 42% | 1.18% | 0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.102% | -3.6% | 690 |
| HRTX@2014-01-23 | HRTX | 0.057% | 2.0% | 571 |
| OSTK@2004-01-02 | OSTK | -0.053% | -1.9% | 776 |
| MAXR@2017-10-10 | MAXR | 0.046% | 1.6% | 329 |
| ARVN@2018-09-27 | ARVN | -0.046% | -1.6% | 112 |
| SPPI@2004-01-02 | SPPI | 0.044% | 1.6% | 681 |
| HP@2004-01-02 | HP | 0.042% | 1.5% | 1020 |
| KRYS@2017-09-20 | KRYS | 0.042% | 1.5% | 271 |
| AIMT@2015-08-06 | AIMT | 0.040% | 1.4% | 402 |
| TK@2004-01-02 | TK | -0.039% | -1.4% | 828 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00247 | 281.1% | -0.6956% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00212 | 171.6% | 0.3636% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00310 | 108.0% | -0.3349% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00240 | 121.7% | 0.2916% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00277 | 95.1% | -0.2633% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00312 | 81.1% | -0.2531% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00194 | 130.4% | 0.2525% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00222 | 112.2% | -0.2484% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00144 | 170.8% | 0.2464% | 0.9% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00356 | 67.1% | -0.2389% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.13 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **7,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
