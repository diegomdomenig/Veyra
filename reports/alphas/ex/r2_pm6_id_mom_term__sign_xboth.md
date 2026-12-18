# r2_pm6_id_mom_term__sign_xboth

Intraday up/down-day balance with total 12-1 T-stat and total-return balance regressed out.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.81 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 13% / -12% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.02 |
| residual Sharpe after momentum and reversal | 0.81 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.44 |
| rank IC x 100 | 0.18 | 0.28 |
| IC t-stat | 3.19 | 3.30 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.07 |
| Sharpe, gross, best-net half-life | 0.72 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.81** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.34 | 0.40 | -0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.32 | 0.04 | 0.03 | -0.31 | -0.07 | 0.09 | -0.05 | 0.11 | 0.03 | 0.05 | 0.17 | 0.08 | -0.19 | 0.19 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.34 | -0.79% | 0.97% | 7.7% |
| 2 | -0.22 | 0.38 | -0.29% | 0.52% | 4.1% |
| 5 | -0.06 | 0.45 | -0.08% | 0.40% | 3.1% |
| 10 | 0.06 | 0.53 | 0.08% | 0.34% | 2.7% |
| 20 | 0.18 | 0.61 | 0.22% | 0.30% | 2.4% |
| 40 | 0.27 | 0.69 | 0.34% | 0.28% | 2.2% |
| 60 | 0.31 | 0.72 | 0.40% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.19 | 0.19 | 0.19 | 0.20 | 0.21 | 0.22 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 | 0.24 | 0.25 | 0.26 | 0.26 | 0.27 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.25 | 1.88 | 2.18 | 1.34 | 2.25 | 1.88 |
| 2013 | 0.08 | 1.31 | 0.89 | 0.63 | -0.47 | 1.31 | 0.89 |
| 2014 | 0.30 | 1.79 | 1.30 | 1.78 | 0.51 | 1.79 | 1.30 |
| 2015 | 0.12 | -0.23 | -0.72 | 0.02 | -1.18 | -0.23 | -0.72 |
| 2016 | 0.21 | 1.67 | 1.22 | 1.48 | 0.43 | 1.67 | 1.22 |
| 2017 | -0.07 | -0.05 | -0.54 | 0.49 | -0.76 | -0.05 | -0.54 |
| 2018 | 0.71 | 3.31 | 2.91 | 2.48 | 1.55 | 3.31 | 2.91 |
| 2019 | 0.14 | -0.91 | -1.32 | -0.22 | -1.22 | -0.91 | -1.32 |
| 2020 | -0.09 | -0.46 | -0.82 | -2.08 | -2.81 | -0.46 | -0.82 |
| 2021 | -0.01 | -0.57 | -0.92 | -1.45 | -2.30 | -0.57 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: -39% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.01% against 0.92%).
- Against the market: long side 0.32% a year (Sharpe 0.49), short side 0.60% (Sharpe 0.74; positive = its names lagged the market); long share 35%. Raw: long 8.19%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.81% | 1.03 | 0.34 |
| mid | 12% | 0.11% | 0.15 | 0.33 |
| high | -0% | -0.00% | -0.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.050% | -5.4% | 985 |
| AVII@2004-01-02 | SRPT | -0.046% | -5.0% | 2328 |
| SPWRA@2008-09-30 | SPWR | -0.045% | -4.9% | 2331 |
| NVDA@2004-01-02 | NVDA | -0.041% | -4.4% | 2517 |
| TGH@2007-10-10 | TGH | 0.035% | 3.8% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.035% | 3.8% | 903 |
| TDSC@2004-01-02 | DDD | -0.035% | -3.7% | 2434 |
| CLVS@2011-11-16 | CLVS | 0.033% | 3.6% | 1913 |
| APPY@2007-08-28 | RIOT | -0.033% | -3.6% | 439 |
| CTRN@2005-05-18 | CTRN | 0.031% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00169 | 199.7% | -0.3367% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00158 | 145.0% | 0.2297% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1703% | -1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00187 | 87.3% | -0.1631% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00102 | 140.1% | -0.1429% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00175 | -81.2% | 0.1421% | 1.5% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00120 | 109.7% | -0.1320% | -1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00207 | -62.9% | 0.1301% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00122 | 101.1% | -0.1231% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1219% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -95% of the gross P&L (13% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.51% against 0.43%).
- Against the market: long side 0.16% a year (Sharpe 0.24), short side 0.27% (Sharpe 0.35; positive = its names lagged the market); long share 38%. Raw: long 8.03%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 156% | 0.68% | 0.85 | 0.34 |
| mid | 24% | 0.10% | 0.15 | 0.33 |
| high | -80% | -0.34% | -0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.042% | -9.7% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.041% | -9.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.037% | -8.6% | 2331 |
| CONN@2004-01-02 | CONN | 0.035% | 8.1% | 1970 |
| NVDA@2004-01-02 | NVDA | -0.034% | -7.9% | 2517 |
| AG@2010-12-15 | AG | -0.034% | -7.8% | 2245 |
| NVAX@2004-01-02 | NVAX | -0.033% | -7.7% | 985 |
| TGH@2007-10-10 | TGH | 0.031% | 7.2% | 2517 |
| TDSC@2004-01-02 | DDD | -0.030% | -6.9% | 2434 |
| CTRN@2005-05-18 | CTRN | 0.028% | 6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00152 | 199.7% | -0.3028% | -7.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1824% | -4.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00106 | 140.1% | -0.1485% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00089 | 146.0% | -0.1298% | -3.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00142 | 91.1% | -0.1296% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1295% | 3.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00154 | -81.2% | 0.1253% | 2.9% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00143 | 87.3% | -0.1249% | -2.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1210% | -2.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00188 | -62.9% | 0.1180% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.25 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **5,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
