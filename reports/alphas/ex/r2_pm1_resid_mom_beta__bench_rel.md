# r2_pm1_resid_mom_beta__bench_rel

Benchmark: T-stat of the industry-relative return, 12-1 (old mom_resid).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.08 |
| residual Sharpe after momentum and reversal | -0.07 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.09 |
| rank IC x 100 | 0.89 | 0.95 |
| IC t-stat | 4.57 | 3.66 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.25 |
| Sharpe, gross, best-net half-life | 0.35 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **-0.07** | 0.91 | 0.02 | 0.90 |
| unsmoothed (h0) | 0.34 | -0.28 | 1.01 | 0.00 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.17 | 0.00 | -0.04 | 0.04 | 0.92 | -0.02 | 0.47 | 0.11 | -0.30 | -0.39 | -0.29 | -0.19 | 0.34 | 0.90 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.34 | 0.09% | 1.24% | 9.8% |
| 2 | 0.16 | 0.34 | 0.72% | 0.60% | 4.8% |
| 5 | 0.19 | 0.34 | 0.87% | 0.45% | 3.6% |
| 10 | 0.20 | 0.34 | 0.90% | 0.38% | 3.0% |
| 20 | 0.20 | 0.33 | 0.88% | 0.33% | 2.6% |
| 40 | 0.20 | 0.33 | 0.89% | 0.31% | 2.4% |
| 60 | 0.22 | 0.35 | 0.98% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.88 | 0.88 | 0.87 | 0.88 | 0.88 | 0.88 | 0.88 | 0.86 | 0.85 | 0.86 | 0.85 | 0.83 | 0.82 | 0.82 | 0.83 | 0.83 | 0.82 | 0.81 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 0.45 | 0.27 | 0.35 | -0.11 | 0.45 | 0.27 |
| 2013 | 0.69 | 0.78 | 0.58 | 0.76 | 0.24 | 0.78 | 0.58 |
| 2014 | 0.72 | 0.38 | 0.18 | 0.66 | 0.14 | 0.38 | 0.18 |
| 2015 | 2.28 | 1.49 | 1.38 | 1.47 | 1.21 | 1.49 | 1.38 |
| 2016 | -0.13 | -1.44 | -1.57 | -1.19 | -1.59 | -1.44 | -1.57 |
| 2017 | 1.11 | 0.80 | 0.64 | 0.89 | 0.48 | 0.80 | 0.64 |
| 2018 | 1.08 | 0.40 | 0.25 | 0.78 | 0.42 | 0.40 | 0.25 |
| 2019 | 0.16 | -0.34 | -0.46 | -0.52 | -0.84 | -0.34 | -0.46 |
| 2020 | 1.05 | 0.52 | 0.43 | -0.03 | -0.23 | 0.52 | 0.43 |
| 2021 | 1.29 | 0.65 | 0.53 | 0.80 | 0.48 | 0.65 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -71% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.54% against 1.53%).
- Against the market: long side 0.91% a year (Sharpe 0.37), short side 0.61% (Sharpe 0.29; positive = its names lagged the market); long share 60%. Raw: long 8.75%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.32 |
| mid | 69% | 1.05% | 0.57 | 0.34 |
| high | 30% | 0.46% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.047% | 3.1% | 989 |
| AXSM@2015-11-19 | AXSM | 0.043% | 2.8% | 695 |
| WLT@2004-01-02 | WLT | 0.042% | 2.7% | 670 |
| AMC@2013-12-18 | AMC | -0.037% | -2.4% | 1491 |
| NVDA@2004-01-02 | NVDA | 0.036% | 2.4% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.035% | 2.3% | 1802 |
| AMD@2004-01-02 | AMD | 0.035% | 2.3% | 1532 |
| SDRL@2010-04-15 | SDRL | 0.034% | 2.2% | 1151 |
| INHX@2004-06-04 |  | 0.034% | 2.2% | 40 |
| AVII@2004-01-02 | SRPT | 0.033% | 2.2% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00230 | 140.1% | 0.3217% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00151 | 145.0% | 0.2194% | 1.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00203 | 87.3% | 0.1771% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00088 | 199.7% | 0.1760% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00216 | -81.2% | -0.1755% | -1.2% | yes |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00070 | 229.0% | -0.1605% | -1.1% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00054 | 281.1% | 0.1525% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00210 | 70.5% | 0.1483% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1422% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00145 | 97.6% | -0.1412% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -94% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.55% against 1.57%).
- Against the market: long side 1.09% a year (Sharpe 0.44), short side 0.49% (Sharpe 0.22; positive = its names lagged the market); long share 69%. Raw: long 8.93%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.09% | -0.06 | 0.32 |
| mid | 71% | 1.12% | 0.59 | 0.34 |
| high | 34% | 0.54% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.041% | 2.6% | 2075 |
| ENPH@2012-03-30 | ENPH | 0.041% | 2.6% | 989 |
| ARIA@2004-01-02 |  | 0.037% | 2.3% | 1257 |
| NVDA@2004-01-02 | NVDA | 0.037% | 2.3% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.034% | 2.1% | 695 |
| TGTX@2013-05-30 | TGTX | 0.033% | 2.1% | 1558 |
| AEGR@2010-10-22 | AEGR | 0.032% | 2.0% | 817 |
| WLT@2004-01-02 | WLT | 0.031% | 2.0% | 670 |
| GNRC@2010-02-11 | GNRC | 0.030% | 1.9% | 2517 |
| IMMU@2004-01-02 |  | 0.030% | 1.9% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00184 | 140.1% | 0.2584% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00152 | 130.0% | -0.1982% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00130 | 145.0% | 0.1891% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1676% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1566% | 1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00188 | -81.2% | -0.1524% | -1.0% | yes |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00051 | 281.1% | 0.1446% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1402% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1385% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1385% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.93 | 1.13 |

## Trials

Trials in this window, every evaluation counted: **1,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
