# r2_pa1_etf_resid_s__pcablend

Equal blend of the ranks of PA1 (ETF hedge) and the PCA s-score control (bars to t-1): two residual engines whose P&Ls correlate ~0.6.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.94 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.25 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.95% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.07 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.07 | 0.96 |
| residual Sharpe after momentum and reversal | 0.94 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.12 |
| rank IC x 100 | 0.13 | 0.15 |
| IC t-stat | 1.35 | 1.51 |
| P&L t-stat, gross, unsmoothed | 2.53 | 2.39 |
| Sharpe, gross, best-net half-life | 1.05 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **0.94** | -0.01 | 0.23 | 0.27 |
| unsmoothed (h0) | 1.07 | 0.69 | 0.02 | 0.39 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.31 | 0.03 | -0.09 | 0.04 | 0.23 | -0.10 | -0.37 | 0.04 | -0.23 | 0.06 | 0.16 | 0.11 | 0.10 | -0.02 | 0.26 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 1.07 | -2.15% | 4.00% | 31.7% |
| 2 | 0.03 | 1.20 | 0.05% | 1.85% | 14.7% |
| 5 | 0.26 | 1.20 | 0.44% | 1.34% | 10.7% |
| 10 | 0.33 | 1.15 | 0.55% | 1.12% | 8.9% |
| 20 | 0.33 | 1.05 | 0.57% | 0.97% | 7.7% |
| 40 | 0.28 | 0.89 | 0.52% | 0.86% | 6.9% |
| 60 | 0.24 | 0.78 | 0.47% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.16 | 0.14 | 0.16 | 0.15 | 0.12 | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.06 | 0.08 | 0.09 | 0.06 | 0.03 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.48 | 1.08 | 2.30 | -1.68 | 2.62 | 1.73 |
| 2013 | 0.10 | -0.68 | -2.31 | 0.03 | -4.32 | -0.50 | -1.65 |
| 2014 | 0.27 | -0.33 | -1.56 | 0.13 | -2.96 | -1.00 | -1.79 |
| 2015 | 0.07 | 0.10 | -1.18 | 1.33 | -2.17 | -1.20 | -2.05 |
| 2016 | 0.19 | 1.80 | 0.70 | 0.90 | -1.95 | 2.08 | 1.22 |
| 2017 | 0.18 | 1.38 | -0.05 | 0.71 | -3.18 | 2.02 | 1.01 |
| 2018 | 0.18 | 1.13 | -0.10 | 2.11 | -1.09 | 0.03 | -0.87 |
| 2019 | -0.41 | 0.84 | -0.38 | -0.64 | -3.85 | 1.46 | 0.56 |
| 2020 | 0.19 | 2.08 | 1.61 | 2.02 | 1.05 | 2.07 | 1.67 |
| 2021 | 0.20 | 2.22 | 1.42 | 1.50 | -0.39 | 2.02 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.07% against 2.03%).
- Against the market: long side 0.99% a year (Sharpe 1.11), short side 1.04% (Sharpe 1.15; positive = its names lagged the market); long share 49%. Raw: long 8.87%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.60% | 0.74 | 0.33 |
| mid | 40% | 0.82% | 1.01 | 0.33 |
| high | 31% | 0.62% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.048% | -2.4% | 2005 |
| INSM@2004-01-02 | INSM | 0.032% | 1.6% | 2054 |
| TGI@2004-01-02 | TGI | 0.029% | 1.4% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.4% | 1615 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.3% | 1448 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.2% | 2512 |
| AG@2010-12-15 | AG | -0.025% | -1.2% | 2209 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.2% | 1788 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.2% | 883 |
| MRTX@2013-07-15 | MRTX | -0.023% | -1.1% | 1089 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00119 | 281.1% | -0.3338% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2234% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1793% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1286% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1227% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00073 | 140.1% | 0.1018% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00093 | 108.0% | -0.1007% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00107 | 92.6% | -0.0989% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00076 | 119.6% | 0.0905% | 0.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00130 | 68.1% | -0.0885% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.19% against 2.10%).
- Against the market: long side 1.13% a year (Sharpe 1.14), short side 0.97% (Sharpe 0.90; positive = its names lagged the market); long share 54%. Raw: long 9.01%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.64% | 0.78 | 0.33 |
| mid | 36% | 0.75% | 0.82 | 0.33 |
| high | 34% | 0.71% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.042% | 2.0% | 2022 |
| ICPT@2012-10-11 | ICPT | -0.036% | -1.7% | 1952 |
| PBYI@2012-10-19 | PBYI | 0.029% | 1.4% | 1785 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.3% | 1604 |
| LL@2007-11-09 | LL | 0.028% | 1.3% | 1978 |
| TK@2004-01-02 | TK | -0.028% | -1.3% | 1692 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2458 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.2% | 2478 |
| TEX@2004-01-02 | TEX | 0.026% | 1.2% | 2470 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.2% | 2291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2900% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1724% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1518% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1434% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1394% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1235% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1199% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1153% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00110 | 95.1% | -0.1046% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00072 | 145.0% | 0.1043% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.04 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **7,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
