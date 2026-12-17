# r2_pa3_voltime_resid_s__rs

The plain PCA residual, then each day x min(Vbar / dv, 3) before the OU fit.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.28 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.67 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 11% / 5% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.11.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.61 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.47 | 0.53 |
| residual Sharpe after momentum and reversal | 0.28 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.71 |
| rank IC x 100 | -0.07 | 0.21 |
| IC t-stat | -1.04 | 2.22 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.55 |
| Sharpe, gross, best-net half-life | 0.36 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.62 | **0.28** | 0.05 | 0.15 | 0.19 |
| unsmoothed (h0) | 0.47 | 0.09 | 0.04 | 0.18 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.17 | 0.24 | -0.08 | 0.04 | 0.14 | 0.36 | -0.25 | 0.06 | -0.09 | -0.10 | -0.04 | -0.15 | -0.07 | 0.05 | 0.25 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.86 | 0.47 | -4.32% | 4.79% | 38.0% |
| 2 | -1.06 | 0.59 | -1.51% | 2.10% | 16.7% |
| 5 | -0.56 | 0.62 | -0.78% | 1.40% | 11.1% |
| 10 | -0.40 | 0.55 | -0.55% | 1.06% | 8.4% |
| 20 | -0.29 | 0.47 | -0.42% | 0.83% | 6.5% |
| 40 | -0.22 | 0.40 | -0.32% | 0.66% | 5.3% |
| 60 | -0.19 | 0.36 | -0.29% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.01 | -0.00 | 0.02 | 0.06 | 0.06 | 0.05 | 0.03 | 0.02 | 0.05 | 0.07 | 0.05 | 0.06 | 0.04 | 0.06 | 0.05 | 0.04 | -0.03 | -0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.83 | -2.58 | -0.82 | -6.19 | -0.73 | -1.47 |
| 2013 | 0.09 | 1.16 | -0.57 | 1.74 | -3.78 | 0.17 | -0.48 |
| 2014 | 0.19 | 0.31 | -1.19 | 0.94 | -3.76 | -1.00 | -1.55 |
| 2015 | 0.23 | 1.07 | -0.50 | 1.20 | -3.69 | 0.14 | -0.42 |
| 2016 | -0.34 | 0.02 | -1.27 | -0.82 | -4.80 | 0.03 | -0.59 |
| 2017 | 0.25 | 2.28 | 0.82 | 1.71 | -3.30 | 2.03 | 1.51 |
| 2018 | 0.00 | 1.00 | -0.33 | 1.44 | -2.66 | 0.26 | -0.34 |
| 2019 | -0.33 | 0.14 | -1.47 | -0.36 | -4.83 | 0.76 | 0.14 |
| 2020 | -0.35 | 0.03 | -0.60 | -0.14 | -1.68 | 0.23 | -0.19 |
| 2021 | -0.04 | 1.93 | 0.81 | 1.62 | -1.65 | 1.25 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.62

- Top 1% of name-days: 124% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.90% against 0.87%).
- Against the market: long side 0.15% a year (Sharpe 0.20), short side 0.72% (Sharpe 0.94; positive = its names lagged the market); long share 18%. Raw: long 8.00%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.45% | 0.52 | 0.34 |
| mid | 33% | 0.29% | 0.37 | 0.33 |
| high | 16% | 0.14% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRA@2009-12-17 | KRA | -0.033% | -3.7% | 2359 |
| SMTC@2004-01-02 | SMTC | 0.029% | 3.3% | 2414 |
| ICPT@2004-01-02 | ICPT | -0.028% | -3.3% | 1889 |
| SNTA@2007-02-06 | MDGL | 0.028% | 3.2% | 1246 |
| ANF@2004-01-02 | ANF | 0.028% | 3.2% | 2439 |
| BTE@2006-03-27 | BTE | -0.027% | -3.1% | 954 |
| UCO@2004-01-02 | AROC | 0.026% | 3.0% | 1937 |
| INSM@2004-01-02 | INSM | 0.026% | 2.9% | 2028 |
| AXSM@2015-11-19 | AXSM | -0.025% | -2.8% | 651 |
| SPWRA@2008-09-30 | SPWR | 0.023% | 2.6% | 2242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00090 | 281.1% | -0.2530% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1834% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00111 | 146.0% | 0.1623% | 1.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00083 | 188.8% | 0.1577% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1562% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1330% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1264% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1181% | -1.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00152 | 76.6% | 0.1162% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00101 | 112.2% | -0.1137% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 144% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.74% against 0.72%).
- Against the market: long side 0.24% a year (Sharpe 0.27), short side 0.47% (Sharpe 0.60; positive = its names lagged the market); long share 34%. Raw: long 8.10%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.21% | 0.24 | 0.33 |
| mid | 14% | 0.10% | 0.13 | 0.33 |
| high | 57% | 0.41% | 0.59 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.030% | 4.2% | 1873 |
| KRA@2009-12-17 | KRA | -0.030% | -4.2% | 2043 |
| ICPT@2004-01-02 | ICPT | -0.030% | -4.1% | 1695 |
| BTE@2006-03-27 | BTE | -0.029% | -4.0% | 895 |
| SNTA@2007-02-06 | MDGL | 0.025% | 3.5% | 1083 |
| NCR@2004-01-02 | NCR | -0.025% | -3.4% | 2124 |
| OFG@2004-01-02 | OFG | -0.024% | -3.3% | 2206 |
| VVI@2004-01-02 | VVI | -0.023% | -3.3% | 2215 |
| IPXL@2004-01-02 |  | 0.023% | 3.2% | 1309 |
| SPWRA@2008-09-30 | SPWR | 0.023% | 3.1% | 2024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00077 | 281.1% | -0.2170% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00145 | 146.0% | 0.2110% | 2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00094 | 170.8% | 0.1605% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1590% | 2.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00175 | 73.9% | 0.1293% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1281% | 1.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00163 | 76.6% | 0.1252% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1119% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1092% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1091% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **3,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
