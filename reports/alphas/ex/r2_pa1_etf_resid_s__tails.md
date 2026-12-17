# r2_pa1_etf_resid_s__tails

PA1 traded as Avellaneda-Lee bands: in when |s| > 1.25, out when |s| < 0.5.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.79 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.17 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 16% / -5% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.80% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.88 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.88 | 0.71 |
| residual Sharpe after momentum and reversal | 0.79 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.97 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 1.88 | 2.05 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.88 |
| Sharpe, gross, best-net half-life | 0.95 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.37 |
| best-net half-life | 20 | 20 |
| style R² | 0.28 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.08 | **0.79** | 0.00 | 0.36 | 0.33 |
| unsmoothed (h0) | 0.88 | 0.44 | 0.05 | 0.68 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | 0.03 | -0.09 | 0.04 | 0.20 | -0.12 | -0.42 | 0.03 | -0.19 | 0.03 | 0.16 | 0.11 | 0.04 | -0.01 | 0.28 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.88 | -3.20% | 5.90% | 46.9% |
| 2 | -0.04 | 1.03 | -0.12% | 2.70% | 21.4% |
| 5 | 0.24 | 1.08 | 0.56% | 1.73% | 13.7% |
| 10 | 0.34 | 1.05 | 0.70% | 1.23% | 9.8% |
| 20 | 0.35 | 0.95 | 0.68% | 0.92% | 7.3% |
| 40 | 0.28 | 0.79 | 0.55% | 0.72% | 5.8% |
| 60 | 0.22 | 0.68 | 0.43% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.16 | 0.17 | 0.17 | 0.19 | 0.20 | 0.18 | 0.15 | 0.12 | 0.10 | 0.11 | 0.08 | 0.10 | 0.06 | 0.05 | 0.05 | 0.03 | 0.01 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.81 | 1.52 | 2.78 | -0.75 | 2.49 | 1.72 |
| 2013 | -0.01 | -1.36 | -2.89 | -0.96 | -4.83 | -0.92 | -1.89 |
| 2014 | 0.44 | -0.22 | -1.31 | 0.36 | -2.43 | -1.13 | -1.74 |
| 2015 | 0.22 | 0.35 | -0.79 | 1.25 | -1.50 | -0.29 | -0.96 |
| 2016 | 0.35 | 1.99 | 0.92 | 1.20 | -1.47 | 2.71 | 1.95 |
| 2017 | -0.02 | 0.57 | -0.80 | -0.47 | -3.78 | 1.10 | 0.20 |
| 2018 | 0.10 | 1.11 | -0.06 | 1.60 | -1.32 | -0.06 | -0.85 |
| 2019 | -0.20 | 1.08 | 0.02 | -0.78 | -3.47 | 1.44 | 0.73 |
| 2020 | 0.19 | 1.76 | 1.35 | 1.75 | 0.92 | 1.85 | 1.52 |
| 2021 | 0.38 | 1.95 | 1.21 | 1.36 | -0.28 | 1.67 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.08

- Top 1% of name-days: 64% of the gross P&L (16% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.69% against 2.54%).
- Against the market: long side 1.47% a year (Sharpe 1.16), short side 1.07% (Sharpe 0.76; positive = its names lagged the market); long share 58%. Raw: long 9.32%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.80% | 0.74 | 0.33 |
| mid | 39% | 1.00% | 0.90 | 0.33 |
| high | 29% | 0.74% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.099% | -3.9% | 2014 |
| HRTX@2014-01-23 | HRTX | 0.044% | 1.7% | 1590 |
| MAXR@2017-10-10 | MAXR | 0.038% | 1.5% | 744 |
| ITCI@2014-01-31 | ITCI | -0.034% | -1.3% | 1589 |
| OSTK@2004-01-02 | OSTK | -0.033% | -1.3% | 2177 |
| CLR@2007-05-15 | CLR | -0.030% | -1.2% | 2517 |
| HP@2004-01-02 | HP | 0.030% | 1.2% | 2517 |
| CTMX@2015-10-08 | CTMX | -0.030% | -1.2% | 904 |
| MRTX@2013-07-15 | MRTX | -0.030% | -1.2% | 1087 |
| CONN@2004-01-02 | CONN | 0.030% | 1.2% | 1966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00252 | 281.1% | -0.7074% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00211 | 193.5% | -0.4090% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 130.4% | 0.2454% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00222 | 109.7% | 0.2433% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00216 | 108.0% | -0.2335% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00207 | 112.2% | -0.2321% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00148 | 151.2% | -0.2240% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00144 | 130.0% | 0.1871% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1763% | 0.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00251 | 68.1% | -0.1709% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.24% against 2.95%).
- Against the market: long side 1.88% a year (Sharpe 1.06), short side 1.08% (Sharpe 0.54; positive = its names lagged the market); long share 64%. Raw: long 9.73%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.75% | 0.54 | 0.33 |
| mid | 39% | 1.14% | 0.74 | 0.33 |
| high | 36% | 1.06% | 0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.099% | -3.4% | 688 |
| HRTX@2014-01-23 | HRTX | 0.058% | 2.0% | 567 |
| OSTK@2004-01-02 | OSTK | -0.051% | -1.7% | 790 |
| MAXR@2017-10-10 | MAXR | 0.047% | 1.6% | 329 |
| ARVN@2018-09-27 | ARVN | -0.046% | -1.6% | 109 |
| SPPI@2004-01-02 | SPPI | 0.044% | 1.5% | 684 |
| CSTM@2013-05-23 | CSTM | 0.043% | 1.4% | 628 |
| KRYS@2017-09-20 | KRYS | 0.041% | 1.4% | 267 |
| HP@2004-01-02 | HP | 0.041% | 1.4% | 1017 |
| AIMT@2015-08-06 | AIMT | 0.040% | 1.3% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00235 | 281.1% | -0.6593% | -2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00212 | 171.6% | 0.3633% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00318 | 108.0% | -0.3437% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00236 | 121.7% | 0.2866% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00157 | 170.8% | 0.2679% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00205 | 130.4% | 0.2677% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00177 | 151.2% | -0.2670% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00281 | 95.1% | -0.2670% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00321 | 81.1% | -0.2601% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00223 | 112.2% | -0.2500% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.14 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **1,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
