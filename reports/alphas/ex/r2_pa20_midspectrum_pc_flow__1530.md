# r2_pa20_midspectrum_pc_flow__1530

PA20 with the partial day t to 15:30 as the newer of the 2 days (factor returns from close t-1 to 15:30 on the same loadings).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -969% / 17% / 325% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -3.00 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 13.6% |
| cost-model cost a year | 5.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.04 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | 0.04 |
| residual Sharpe after momentum and reversal | 0.13 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.03 |
| rank IC x 100 | -0.07 | -0.07 |
| IC t-stat | -0.97 | -1.01 |
| P&L t-stat, gross, unsmoothed | 0.04 | 0.13 |
| Sharpe, gross, best-net half-life | 0.05 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **0.13** | 0.17 | -0.14 | 0.23 |
| unsmoothed (h0) | 0.01 | 0.21 | -0.02 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | 0.01 | -0.01 | -0.03 | -0.07 | 0.36 | 0.25 | 0.05 | 0.21 | -0.13 | -0.20 | -0.08 | -0.10 | 0.08 | 0.24 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.61 | 0.01 | -12.12% | 11.89% | 94.4% |
| 2 | -4.77 | -0.43 | -8.23% | 7.25% | 57.5% |
| 5 | -3.46 | -0.50 | -6.14% | 5.01% | 39.8% |
| 10 | -2.67 | -0.45 | -4.72% | 3.68% | 29.2% |
| 20 | -1.92 | -0.28 | -3.43% | 2.68% | 21.3% |
| 40 | -1.30 | -0.10 | -2.43% | 1.99% | 15.8% |
| 60 | -0.96 | 0.05 | -1.86% | 1.71% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.04 | -0.06 | 0.00 | -0.08 | -0.05 | 0.03 | -0.00 | -0.05 | -0.01 | 0.05 | 0.05 | -0.03 | 0.02 | 0.10 | 0.12 | 0.06 | 0.08 | 0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.44 | -0.88 | 0.83 | -10.24 | 0.44 | -0.88 |
| 2013 | 0.21 | 0.96 | -0.30 | 0.70 | -10.17 | 0.96 | -0.30 |
| 2014 | 0.20 | 0.30 | -0.90 | 1.56 | -8.75 | 0.30 | -0.90 |
| 2015 | -0.25 | 0.47 | -0.65 | -0.73 | -9.88 | 0.47 | -0.65 |
| 2016 | -0.21 | -1.75 | -3.10 | -0.72 | -9.69 | -1.75 | -3.10 |
| 2017 | -0.02 | 0.41 | -0.83 | 0.27 | -9.32 | 0.41 | -0.83 |
| 2018 | -0.40 | 1.71 | 0.60 | -2.24 | -11.86 | 1.71 | 0.60 |
| 2019 | -0.08 | -0.57 | -1.63 | 0.63 | -8.47 | -0.57 | -1.63 |
| 2020 | -0.13 | -0.53 | -1.18 | 0.53 | -3.83 | -0.53 | -1.18 |
| 2021 | -0.30 | -0.21 | -1.03 | -0.52 | -5.99 | -0.21 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -969% of the gross P&L (17% of the absolute contributions); top 10 names: 325%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.25% against 0.10%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share 43%. Raw: long 7.91%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 291% | 0.30% | 0.28 | 0.36 |
| mid | 167% | 0.17% | 0.16 | 0.34 |
| high | -358% | -0.37% | -0.37 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.088% | 84.9% | 2283 |
| DVAX@2004-02-19 | DVAX | 0.056% | 54.4% | 996 |
| SDRL@2010-04-15 | SDRL | 0.056% | 53.9% | 1150 |
| MRTX@2013-07-15 | MRTX | 0.053% | 51.3% | 1107 |
| CLN@2004-01-02 | CLSN | -0.052% | -50.6% | 20 |
| NBR@2004-01-02 | NBR | 0.048% | 46.4% | 2075 |
| BE@2018-07-25 | BE | 0.047% | 45.2% | 543 |
| PTIE@2004-01-02 | SAVA | -0.046% | -44.1% | 203 |
| ENDP@2004-01-02 | ENDP | 0.045% | 43.1% | 1942 |
| CWEI@2004-01-02 |  | 0.042% | 40.5% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00528 | -81.2% | -0.4286% | -41.5% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00140 | 295.4% | -0.4132% | -40.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00569 | 68.6% | 0.3902% | 37.7% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00803 | 47.2% | -0.3788% | -36.6% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00852 | 43.1% | -0.3670% | -35.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00247 | 145.0% | -0.3575% | -34.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00242 | 134.8% | 0.3258% | 31.5% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.01018 | 31.8% | 0.3241% | 31.3% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00743 | -42.5% | 0.3159% | 30.5% |  |
| 2021-12-08 | VIH@2020-11-19 | BKKT | -0.00827 | 29.8% | -0.2462% | -23.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 2489% of the gross P&L (12% of the absolute contributions); top 10 names: 242%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.02%).
- Against the market: long side -0.18% a year (Sharpe -0.16), short side 0.20% (Sharpe 0.17; positive = its names lagged the market); long share -898%. Raw: long 7.70%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1478% | 0.28% | 0.31 | 0.35 |
| mid | 643% | 0.12% | 0.13 | 0.34 |
| high | -2020% | -0.38% | -0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.047% | -246.6% | 2302 |
| PRTA@2012-12-21 | PRTA | -0.043% | -227.5% | 1908 |
| NVAX@2004-01-02 | NVAX | 0.039% | 204.3% | 955 |
| TDSC@2004-01-02 | DDD | 0.037% | 195.7% | 2430 |
| IIVI@2004-01-02 | IIVI | -0.034% | -178.4% | 2517 |
| WATT@2014-03-28 | WATT | -0.034% | -177.2% | 668 |
| STRP@2013-08-01 |  | 0.032% | 171.6% | 563 |
| AVD@2004-01-02 | AVD | 0.032% | 168.8% | 2118 |
| APPY@2007-08-28 | RIOT | 0.031% | 165.8% | 435 |
| OVAS@2013-04-30 | OVAS | 0.031% | 165.4% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2709% | -143.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2368% | -125.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 230.9% | 0.2191% | 115.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1548% | -81.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00092 | 151.2% | 0.1386% | 73.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1206% | -63.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1144% | -60.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 130.4% | -0.1060% | -56.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00112 | 92.5% | 0.1036% | 54.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00112 | -92.8% | -0.1035% | -54.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.10 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **37,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
