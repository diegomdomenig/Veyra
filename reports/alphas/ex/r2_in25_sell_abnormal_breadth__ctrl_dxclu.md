# r2_in25_sell_abnormal_breadth__ctrl_dxclu

IN25 control: the old dx_insider_sell_cluster (minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last 21 sessions, residualised on the 126-session return rank).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 14% / 22% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.51% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.04 |
| residual Sharpe after momentum and reversal | 0.11 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.19 |
| rank IC x 100 | 0.41 | 0.41 |
| IC t-stat | 2.74 | 2.33 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.13 |
| Sharpe, gross, best-net half-life | 0.36 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.11** | 0.83 | -0.04 | 0.92 |
| unsmoothed (h0) | 0.12 | 0.27 | 0.50 | -0.33 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.21 | 0.17 | 0.02 | -0.03 | -0.02 | 0.90 | 0.02 | 0.32 | 0.23 | -0.35 | -0.36 | -0.29 | -0.27 | 0.26 | 0.88 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.12 | -1.44% | 1.58% | 12.5% |
| 2 | -0.21 | 0.16 | -0.67% | 0.93% | 7.4% |
| 5 | -0.12 | 0.18 | -0.39% | 0.75% | 6.0% |
| 10 | -0.04 | 0.21 | -0.14% | 0.63% | 5.0% |
| 20 | 0.07 | 0.28 | 0.25% | 0.51% | 4.1% |
| 40 | 0.16 | 0.33 | 0.60% | 0.42% | 3.4% |
| 60 | 0.20 | 0.36 | 0.78% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.42 | 0.40 | 0.42 | 0.44 | 0.43 | 0.41 | 0.42 | 0.41 | 0.41 | 0.40 | 0.39 | 0.38 | 0.38 | 0.40 | 0.39 | 0.36 | 0.40 | 0.41 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.15 | -0.09 | -0.52 | -1.52 | 0.15 | -0.09 |
| 2013 | 0.17 | 1.12 | 0.83 | 0.74 | -0.35 | 1.12 | 0.83 |
| 2014 | 0.19 | 0.95 | 0.68 | 0.58 | -0.38 | 0.95 | 0.68 |
| 2015 | 1.05 | 1.14 | 1.00 | 0.87 | 0.33 | 1.14 | 1.00 |
| 2016 | 0.12 | -1.39 | -1.57 | -0.96 | -1.72 | -1.39 | -1.57 |
| 2017 | 0.53 | 0.55 | 0.34 | 1.23 | 0.41 | 0.55 | 0.34 |
| 2018 | 0.81 | 1.04 | 0.86 | 1.22 | 0.49 | 1.04 | 0.86 |
| 2019 | -0.01 | 0.01 | -0.15 | -0.15 | -0.83 | 0.01 | -0.15 |
| 2020 | 0.52 | 0.18 | 0.09 | -0.40 | -0.70 | 0.18 | 0.09 |
| 2021 | 0.57 | 0.75 | 0.58 | -0.03 | -0.65 | 0.75 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -40% of the gross P&L (14% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.29% against 1.42%).
- Against the market: long side 0.94% a year (Sharpe 0.36), short side 0.51% (Sharpe 0.30; positive = its names lagged the market); long share 65%. Raw: long 8.78%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.33 |
| mid | 67% | 0.95% | 0.56 | 0.34 |
| high | 30% | 0.43% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.061% | 4.3% | 695 |
| IMMU@2004-01-02 |  | 0.058% | 4.1% | 926 |
| MARA@2014-07-28 | MARA | -0.052% | -3.6% | 251 |
| SHOP@2015-05-21 | SHOP | 0.052% | 3.6% | 1407 |
| ICPT@2012-10-11 | ICPT | 0.049% | 3.5% | 2014 |
| MAXR@2017-10-10 | MAXR | 0.048% | 3.4% | 756 |
| CCw@2015-06-19 | CC | 0.046% | 3.2% | 1385 |
| AEGR@2010-10-22 | AEGR | 0.046% | 3.2% | 817 |
| SQ@2015-11-19 | SQ | 0.044% | 3.1% | 1279 |
| MGNX@2013-10-10 | MGNX | -0.043% | -3.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00148 | 281.1% | 0.4154% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00288 | 140.1% | 0.4032% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00192 | 145.0% | 0.2789% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00133 | 199.7% | -0.2653% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2550% | -1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00267 | -81.2% | -0.2167% | -1.5% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00208 | 103.9% | 0.2156% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00204 | 98.0% | 0.1998% | 1.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00240 | 70.5% | 0.1694% | 1.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00192 | 87.3% | 0.1679% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -183% of the gross P&L (12% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.34% against 0.39%).
- Against the market: long side 0.28% a year (Sharpe 0.11), short side 0.11% (Sharpe 0.09; positive = its names lagged the market); long share 72%. Raw: long 8.17%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.06% | 0.05 | 0.32 |
| mid | 21% | 0.08% | 0.06 | 0.34 |
| high | 63% | 0.25% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.036% | 9.2% | 2013 |
| OSTK@2004-01-02 | OSTK | 0.036% | 9.1% | 2180 |
| NVAX@2004-01-02 | NVAX | -0.034% | -8.6% | 985 |
| ENPH@2012-03-30 | ENPH | 0.032% | 8.1% | 989 |
| IMMU@2004-01-02 |  | 0.029% | 7.3% | 921 |
| ABFS@2004-01-02 | ARCB | 0.028% | 7.2% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.028% | 7.2% | 525 |
| AXSM@2015-11-19 | AXSM | 0.028% | 7.1% | 695 |
| CLVS@2011-11-16 | CLVS | 0.027% | 6.8% | 1913 |
| TDSC@2004-01-02 | DDD | 0.026% | 6.7% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00185 | 134.8% | -0.2493% | -6.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00081 | 281.1% | 0.2286% | 5.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00157 | 140.1% | 0.2195% | 5.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00157 | 130.0% | -0.2036% | -5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00060 | 295.4% | -0.1760% | -4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00182 | 92.7% | -0.1684% | -4.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1422% | 3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00070 | 199.7% | -0.1399% | -3.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00161 | -81.2% | -0.1307% | -3.3% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1284% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.38 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **53,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
