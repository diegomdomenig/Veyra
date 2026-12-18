# r2_pa1_pca_s_ctrl

Control: the library's PCA s-score (pca_s) on bars to t-1, with the PA1 guards.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.84% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.18 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.04 | 1.01 |
| residual Sharpe after momentum and reversal | 0.96 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.24 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.57 | 0.59 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.60 |
| Sharpe, gross, best-net half-life | 1.00 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.31 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.16 | **0.96** | -0.02 | 0.14 | 0.14 |
| unsmoothed (h0) | 1.04 | 0.76 | -0.00 | 0.19 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.28 | 0.01 | -0.07 | 0.04 | 0.19 | -0.10 | -0.30 | -0.01 | -0.23 | 0.09 | 0.15 | 0.10 | 0.09 | -0.06 | 0.20 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 1.04 | -2.91% | 4.15% | 33.0% |
| 2 | -0.39 | 1.14 | -0.55% | 1.92% | 15.3% |
| 5 | 0.00 | 1.16 | 0.00% | 1.39% | 11.0% |
| 10 | 0.13 | 1.11 | 0.19% | 1.15% | 9.1% |
| 20 | 0.17 | 1.00 | 0.25% | 0.99% | 7.8% |
| 40 | 0.15 | 0.83 | 0.25% | 0.87% | 6.9% |
| 60 | 0.11 | 0.71 | 0.20% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.08 | 0.09 | 0.10 | 0.09 | 0.05 | 0.06 | 0.05 | 0.06 | 0.07 | 0.06 | 0.07 | 0.04 | 0.03 | 0.04 | 0.03 | -0.01 | 0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.48 | 0.92 | 2.46 | -2.01 | 2.50 | 1.48 |
| 2013 | 0.20 | 0.06 | -1.71 | 0.57 | -4.16 | -0.06 | -1.32 |
| 2014 | 0.20 | -0.47 | -1.93 | 0.57 | -3.18 | -1.35 | -2.27 |
| 2015 | -0.01 | 0.36 | -1.11 | 1.13 | -2.87 | -1.28 | -2.25 |
| 2016 | 0.06 | 1.19 | -0.03 | 0.36 | -2.81 | 1.50 | 0.56 |
| 2017 | 0.18 | 1.69 | 0.11 | 1.06 | -3.48 | 2.53 | 1.42 |
| 2018 | 0.15 | 1.16 | -0.15 | 2.18 | -1.31 | 0.09 | -0.85 |
| 2019 | -0.49 | -0.18 | -1.60 | -1.00 | -4.85 | 0.73 | -0.26 |
| 2020 | -0.06 | 2.08 | 1.42 | 1.70 | -0.03 | 2.09 | 1.61 |
| 2021 | -0.03 | 2.24 | 1.29 | 1.35 | -1.07 | 2.29 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.16

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.66% against 1.64%).
- Against the market: long side 0.75% a year (Sharpe 0.96), short side 0.90% (Sharpe 1.17; positive = its names lagged the market); long share 45%. Raw: long 8.62%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.52% | 0.67 | 0.34 |
| mid | 41% | 0.67% | 0.89 | 0.33 |
| high | 28% | 0.45% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -2.7% | 2013 |
| INSM@2004-01-02 | INSM | 0.035% | 2.1% | 2054 |
| AG@2010-12-15 | AG | -0.030% | -1.8% | 2235 |
| SMTC@2004-01-02 | SMTC | 0.029% | 1.8% | 2512 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.8% | 1615 |
| TGI@2004-01-02 | TGI | 0.029% | 1.7% | 2517 |
| SSRI@2004-01-02 | SSRM | -0.028% | -1.7% | 2369 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.6% | 2329 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.6% | 1448 |
| OSTK@2004-01-02 | OSTK | -0.025% | -1.5% | 2179 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00105 | 281.1% | -0.2950% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2049% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1712% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00116 | 112.2% | -0.1303% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 130.4% | 0.1001% | 0.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00111 | 86.9% | 0.0965% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00077 | 119.6% | 0.0922% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00074 | 124.5% | 0.0922% | 0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00079 | 114.4% | -0.0899% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00095 | 92.6% | -0.0884% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.57% against 1.49%).
- Against the market: long side 0.80% a year (Sharpe 1.02), short side 0.70% (Sharpe 0.90; positive = its names lagged the market); long share 53%. Raw: long 8.68%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.52% | 0.69 | 0.34 |
| mid | 33% | 0.49% | 0.63 | 0.33 |
| high | 32% | 0.48% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 2.8% | 2035 |
| SPWRA@2008-09-30 | SPWR | 0.034% | 2.3% | 2320 |
| TEX@2004-01-02 | TEX | 0.034% | 2.2% | 2471 |
| NVAX@2004-01-02 | NVAX | 0.032% | 2.1% | 956 |
| TGI@2004-01-02 | TGI | 0.030% | 2.0% | 2477 |
| HA@2004-01-02 | HA | -0.029% | -1.9% | 2313 |
| OSTK@2004-01-02 | OSTK | -0.028% | -1.9% | 2149 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.8% | 1606 |
| GLNG@2004-01-02 | GLNG | 0.027% | 1.8% | 2488 |
| TK@2004-01-02 | TK | -0.026% | -1.8% | 1693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2471% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1556% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1416% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1394% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1377% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1196% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1193% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1155% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1134% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00066 | 170.8% | 0.1120% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **6,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
