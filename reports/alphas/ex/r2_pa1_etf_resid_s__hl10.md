# r2_pa1_etf_resid_s__hl10

PA1 with the half-life capped at 10 sessions (b).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.91 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.87% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.99 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.95 | 0.77 |
| residual Sharpe after momentum and reversal | 0.91 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.06 |
| rank IC x 100 | 0.17 | 0.21 |
| IC t-stat | 1.62 | 1.83 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.05 |
| Sharpe, gross, best-net half-life | 1.09 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.41 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **0.91** | 0.01 | 0.26 | 0.29 |
| unsmoothed (h0) | 0.95 | 0.49 | 0.05 | 0.45 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | 0.03 | -0.08 | 0.03 | 0.18 | -0.08 | -0.32 | 0.06 | -0.19 | 0.03 | 0.15 | 0.10 | 0.11 | 0.01 | 0.20 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 0.95 | -3.06% | 4.92% | 39.1% |
| 2 | 0.00 | 1.14 | 0.01% | 2.07% | 16.4% |
| 5 | 0.27 | 1.20 | 0.49% | 1.44% | 11.4% |
| 10 | 0.38 | 1.19 | 0.65% | 1.14% | 9.1% |
| 20 | 0.40 | 1.09 | 0.66% | 0.91% | 7.2% |
| 40 | 0.31 | 0.89 | 0.52% | 0.73% | 5.8% |
| 60 | 0.23 | 0.75 | 0.40% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.20 | 0.17 | 0.19 | 0.19 | 0.15 | 0.13 | 0.08 | 0.11 | 0.10 | 0.09 | 0.08 | 0.06 | 0.10 | 0.11 | 0.10 | 0.06 | 0.07 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.44 | 1.02 | 2.06 | -2.57 | 3.18 | 2.24 |
| 2013 | -0.05 | -1.03 | -2.67 | -0.26 | -5.26 | -0.65 | -1.72 |
| 2014 | 0.25 | -0.08 | -1.27 | -0.71 | -4.14 | -0.38 | -1.11 |
| 2015 | 0.22 | 0.32 | -0.90 | 1.41 | -2.16 | -0.37 | -1.11 |
| 2016 | 0.39 | 2.62 | 1.47 | 1.83 | -1.49 | 2.91 | 2.02 |
| 2017 | 0.09 | 0.81 | -0.62 | -0.08 | -4.21 | 0.94 | 0.00 |
| 2018 | 0.11 | 0.82 | -0.45 | 1.52 | -2.10 | -0.40 | -1.28 |
| 2019 | -0.27 | 1.20 | 0.03 | -0.27 | -3.79 | 1.56 | 0.77 |
| 2020 | 0.35 | 1.98 | 1.52 | 1.99 | 0.97 | 2.12 | 1.70 |
| 2021 | 0.29 | 2.02 | 1.26 | 1.18 | -0.78 | 1.53 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.26% against 2.18%).
- Against the market: long side 1.15% a year (Sharpe 1.21), short side 1.04% (Sharpe 1.03; positive = its names lagged the market); long share 53%. Raw: long 9.03%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.74% | 0.85 | 0.33 |
| mid | 35% | 0.76% | 0.89 | 0.33 |
| high | 31% | 0.68% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.051% | -2.3% | 1720 |
| PTCT@2013-06-20 | PTCT | 0.033% | 1.5% | 1651 |
| FOSL@2004-01-02 | FOSL | -0.027% | -1.3% | 1755 |
| UNXLD@2010-12-10 | UNXL | -0.027% | -1.2% | 358 |
| MRTX@2013-07-15 | MRTX | -0.026% | -1.2% | 1000 |
| KMRT@2004-01-02 | SHLD | -0.026% | -1.2% | 1185 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.2% | 1554 |
| STMP@2004-01-02 | STMP | 0.024% | 1.1% | 2034 |
| X@2004-01-02 | X | -0.023% | -1.1% | 2216 |
| VPRT@2005-09-30 | CMPR | 0.023% | 1.1% | 2268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00130 | 281.1% | -0.3655% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00119 | 193.5% | -0.2310% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1783% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1550% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00137 | 109.7% | 0.1506% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1487% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1424% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1232% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00108 | 108.0% | -0.1161% | -0.5% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00187 | 57.4% | 0.1073% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.27% against 2.12%).
- Against the market: long side 1.26% a year (Sharpe 1.20), short side 0.86% (Sharpe 0.61; positive = its names lagged the market); long share 60%. Raw: long 9.14%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.65% | 0.68 | 0.33 |
| mid | 36% | 0.77% | 0.76 | 0.33 |
| high | 33% | 0.70% | 0.68 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.045% | -2.1% | 1455 |
| UNXLD@2010-12-10 | UNXL | -0.030% | -1.4% | 282 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.4% | 1374 |
| KRYS@2017-09-20 | KRYS | 0.029% | 1.4% | 548 |
| SPB@2010-03-18 | SPB | 0.027% | 1.3% | 1923 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.2% | 1986 |
| Z@2011-07-20 | Z | 0.026% | 1.2% | 1802 |
| AHC@2004-01-02 | HES | 0.026% | 1.2% | 2178 |
| ALEC@2019-02-07 | ALEC | 0.025% | 1.2% | 357 |
| GKOS@2015-06-25 | GKOS | 0.025% | 1.2% | 1035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00125 | 281.1% | -0.3525% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1914% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00110 | 171.6% | 0.1883% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00134 | 121.7% | 0.1634% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1629% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1521% | -0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00128 | 112.2% | -0.1433% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00132 | 108.0% | -0.1428% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00130 | 109.7% | 0.1424% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00129 | 95.1% | -0.1225% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.11 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **7,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
