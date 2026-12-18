# r2_nw8_soft_news_reversal__att

Channel version of dx_attention_no_materiality over 3 sessions: after a positive industry-adjusted 3-session return, minus (rank of abnormal article count + 1) x (0.5 - rank of the highest channel materiality: 2 CORP, 1 analyst, 0 soft or none); 0 for other names.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.13% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.80 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.00 | 0.78 |
| residual Sharpe after momentum and reversal | 0.85 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.83 |
| rank IC x 100 | 0.04 | 0.20 |
| IC t-stat | 0.32 | 1.26 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.28 |
| Sharpe, gross, best-net half-life | 0.62 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.12 |
| best-net half-life | 40 | 60 |
| style R² | 0.66 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.01 | **0.85** | -0.03 | 0.78 | 0.88 |
| unsmoothed (h0) | 1.00 | 0.64 | -0.00 | 0.57 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.29 | -0.01 | -0.09 | 0.04 | 0.39 | -0.56 | -0.39 | -0.20 | -0.31 | 0.21 | 0.28 | 0.18 | 0.22 | -0.09 | 0.66 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 1.00 | -6.98% | 9.24% | 73.4% |
| 2 | -1.10 | 1.01 | -3.40% | 6.27% | 49.8% |
| 5 | -0.52 | 0.96 | -1.63% | 4.39% | 34.8% |
| 10 | -0.16 | 0.93 | -0.50% | 3.14% | 24.9% |
| 20 | 0.02 | 0.81 | 0.06% | 2.18% | 17.3% |
| 40 | 0.05 | 0.62 | 0.15% | 1.50% | 11.9% |
| 60 | 0.04 | 0.52 | 0.13% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.07 | -0.16 | -0.05 | 0.05 | -0.13 | -0.18 | -0.17 | 0.06 | 0.22 | 0.03 | -0.08 | -0.08 | -0.00 | 0.01 | -0.01 | -0.00 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.78 | 2.86 | -1.53 | 4.73 | -2.93 | 2.37 | 1.59 |
| 2013 | 0.37 | 3.39 | -1.70 | 3.22 | -5.83 | 2.28 | 1.18 |
| 2014 | -0.36 | 0.24 | -2.97 | -0.49 | -6.76 | -0.08 | -0.88 |
| 2015 | 0.31 | 0.53 | -2.46 | 1.22 | -4.14 | -1.14 | -1.70 |
| 2016 | -0.49 | -0.73 | -3.75 | -0.37 | -5.76 | -0.12 | -0.86 |
| 2017 | 0.19 | 1.17 | -2.44 | 1.28 | -5.05 | 0.42 | -0.38 |
| 2018 | 0.08 | 0.86 | -2.72 | 1.16 | -4.79 | -0.11 | -0.88 |
| 2019 | -0.80 | -0.27 | -3.57 | -1.25 | -7.28 | 1.71 | 0.95 |
| 2020 | 0.44 | 2.13 | 1.20 | 2.20 | 0.54 | 1.05 | 0.76 |
| 2021 | -0.13 | 1.03 | -0.73 | 0.17 | -2.98 | 0.78 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.01

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.12% against 3.12%).
- Against the market: long side 1.45% a year (Sharpe 0.92), short side 1.72% (Sharpe 1.05; positive = its names lagged the market); long share 46%. Raw: long 9.28%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.34% | 0.25 | 0.38 |
| mid | 50% | 1.57% | 1.21 | 0.34 |
| high | 39% | 1.21% | 0.98 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.1% | 2055 |
| BZH@2004-01-02 | BZH | 0.032% | 1.0% | 2307 |
| UBNT@2011-10-14 | UI | -0.031% | -1.0% | 2307 |
| CVI@2007-10-23 | CVI | -0.030% | -0.9% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1340 |
| GTHX@2017-05-17 | GTHX | -0.027% | -0.9% | 861 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.8% | 901 |
| XONE@2013-02-07 |  | -0.026% | -0.8% | 1195 |
| ASF@2004-01-02 | NSP | -0.025% | -0.8% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.025% | 0.8% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1667% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00172 | 95.1% | -0.1638% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00057 | 281.1% | -0.1604% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1470% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1405% | 0.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00188 | 71.9% | -0.1352% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1249% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1243% | 0.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00133 | 92.4% | -0.1230% | -0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00145 | -84.5% | 0.1228% | 0.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.51% against 2.51%).
- Against the market: long side 1.12% a year (Sharpe 0.91), short side 1.42% (Sharpe 1.00; positive = its names lagged the market); long share 44%. Raw: long 8.97%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.73% | 0.63 | 0.39 |
| mid | 46% | 1.16% | 1.05 | 0.34 |
| high | 25% | 0.62% | 0.68 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.4% | 2055 |
| XONE@2013-02-07 |  | -0.030% | -1.2% | 1195 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.1% | 901 |
| USM@2004-01-02 | USM | 0.026% | 1.0% | 2517 |
| CD@2004-01-02 | CAR | -0.026% | -1.0% | 2517 |
| SA@2004-04-20 | SA | -0.024% | -1.0% | 2392 |
| TDS@2004-01-02 | TDS | 0.024% | 1.0% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.024% | 0.9% | 1913 |
| ASF@2004-01-02 | NSP | -0.023% | -0.9% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.023% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2945% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1503% | 0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00125 | 98.0% | -0.1226% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00061 | 193.5% | 0.1184% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00084 | 130.0% | -0.1098% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00037 | 295.4% | 0.1091% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00091 | 108.0% | -0.0980% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00100 | 95.1% | -0.0949% | -0.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00129 | 71.9% | -0.0926% | -0.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00100 | 91.1% | -0.0915% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.11 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **66,719**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
