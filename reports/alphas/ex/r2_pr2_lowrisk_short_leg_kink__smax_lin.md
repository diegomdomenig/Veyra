# r2_pr2_lowrisk_short_leg_kink__smax_lin

Control: minus the SMAX percentile, linear (the old max5 as a rank).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.65 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.84 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.99% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.46 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.65 | 0.44 |
| residual Sharpe after momentum and reversal | 0.65 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.45 |
| rank IC x 100 | 0.21 | 0.06 |
| IC t-stat | 1.91 | 0.49 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.29 |
| Sharpe, gross, best-net half-life | 0.76 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.38 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.80 | **0.65** | -0.13 | 0.28 | 0.27 |
| unsmoothed (h0) | 0.65 | 0.21 | -0.04 | 0.50 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.06 | -0.13 | -0.05 | 0.04 | 0.19 | -0.36 | -0.30 | -0.03 | -0.24 | 0.16 | 0.19 | 0.20 | 0.05 | -0.04 | 0.38 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.65 | -1.30% | 2.83% | 22.5% |
| 2 | -0.01 | 0.74 | -0.03% | 1.60% | 12.7% |
| 5 | 0.15 | 0.80 | 0.34% | 1.25% | 9.9% |
| 10 | 0.19 | 0.76 | 0.44% | 1.04% | 8.3% |
| 20 | 0.09 | 0.55 | 0.22% | 0.87% | 6.9% |
| 40 | -0.11 | 0.24 | -0.32% | 0.73% | 5.8% |
| 60 | -0.23 | 0.07 | -0.69% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.18 | 0.16 | 0.19 | 0.21 | 0.18 | 0.15 | 0.16 | 0.16 | 0.11 | 0.11 | 0.02 | -0.01 | -0.01 | 0.01 | 0.03 | 0.01 | -0.03 | -0.06 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.64 | 0.56 | 1.60 | -0.82 | 1.77 | 0.94 |
| 2013 | 0.10 | -0.93 | -1.99 | -0.63 | -3.13 | -1.01 | -1.84 |
| 2014 | 0.41 | 1.05 | -0.00 | 0.94 | -1.25 | 0.76 | -0.06 |
| 2015 | -0.22 | 0.71 | -0.21 | 0.37 | -1.54 | 0.65 | -0.08 |
| 2016 | 0.74 | 1.80 | 0.93 | 1.75 | -0.05 | 1.51 | 0.80 |
| 2017 | 0.20 | -0.27 | -1.24 | -0.24 | -2.31 | -0.25 | -1.01 |
| 2018 | -0.36 | -0.39 | -1.19 | -0.49 | -2.34 | -0.30 | -0.92 |
| 2019 | 0.25 | 1.30 | 0.43 | 0.49 | -1.42 | 1.00 | 0.29 |
| 2020 | 0.74 | 1.72 | 1.42 | 1.65 | 1.19 | 1.78 | 1.48 |
| 2021 | -0.14 | 0.68 | 0.04 | 0.07 | -1.16 | 0.76 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.80

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.89% against 1.84%).
- Against the market: long side 0.84% a year (Sharpe 0.70), short side 1.06% (Sharpe 0.79; positive = its names lagged the market); long share 44%. Raw: long 8.63%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.72% | 0.73 | 0.34 |
| mid | 39% | 0.72% | 0.74 | 0.34 |
| high | 22% | 0.40% | 0.32 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.042% | -2.3% | 2434 |
| ICPT@2004-01-02 | ICPT | -0.041% | -2.2% | 2014 |
| SRNE@2013-10-25 | SRNE | 0.039% | 2.1% | 885 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.0% | 2181 |
| PTCT@2013-06-20 | PTCT | 0.036% | 2.0% | 1826 |
| GME@2004-01-02 | GME | -0.035% | -1.9% | 2285 |
| TGI@2004-01-02 | TGI | 0.033% | 1.8% | 2517 |
| IDIX@2004-07-22 |  | -0.031% | -1.7% | 314 |
| LXU@2004-01-02 | LXU | -0.031% | -1.7% | 1571 |
| WTW@2004-01-02 | WW | -0.030% | -1.7% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2964% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2045% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1574% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00101 | 146.0% | -0.1478% | -0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1436% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00092 | 151.2% | 0.1386% | 0.8% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00072 | 188.8% | 0.1364% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1359% | 0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00177 | 70.0% | -0.1241% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00139 | 87.7% | -0.1220% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.89% against 1.78%).
- Against the market: long side 0.81% a year (Sharpe 0.58), short side 1.02% (Sharpe 0.66; positive = its names lagged the market); long share 44%. Raw: long 8.61%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.50% | 0.48 | 0.34 |
| mid | 54% | 0.96% | 0.87 | 0.34 |
| high | 18% | 0.32% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.042% | -2.3% | 2181 |
| TDSC@2004-01-02 | DDD | -0.041% | -2.3% | 2434 |
| PTCT@2013-06-20 | PTCT | 0.037% | 2.1% | 1826 |
| SRNE@2013-10-25 | SRNE | 0.036% | 2.0% | 885 |
| ICPT@2004-01-02 | ICPT | -0.034% | -1.9% | 2014 |
| GME@2004-01-02 | GME | -0.029% | -1.6% | 2285 |
| MED@2004-01-02 | MED | -0.028% | -1.6% | 2517 |
| VSTO@2015-02-10 | VSTO | 0.026% | 1.4% | 1491 |
| BOOT@2014-10-30 | BOOT | -0.025% | -1.4% | 1471 |
| IDIX@2004-07-22 |  | -0.024% | -1.4% | 309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2956% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2079% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00064 | 229.0% | -0.1465% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1370% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1346% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00132 | 95.2% | -0.1261% | -0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00171 | 70.0% | -0.1196% | -0.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00212 | 55.7% | -0.1180% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00132 | 87.7% | -0.1154% | -0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00061 | 188.8% | 0.1151% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.21 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **2,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
