# r2_pm7_tug_resid_z__sizecond

rk(Zi) - rk(Zo) in the less liquid half, rk(Zi) alone in the more liquid half, 12-1.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 4.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 1.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.02 |
| residual Sharpe after momentum and reversal | 0.80 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.28 |
| rank IC x 100 | 0.46 | 0.57 |
| IC t-stat | 4.27 | 3.50 |
| P&L t-stat, gross, unsmoothed | 1.87 | 0.06 |
| Sharpe, gross, best-net half-life | 0.79 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.80** | 0.34 | -0.02 | 0.54 |
| unsmoothed (h0) | 0.60 | 0.54 | 0.38 | -0.02 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | -0.01 | 0.03 | -0.03 | -0.18 | 0.71 | 0.05 | 0.30 | 0.16 | -0.27 | -0.29 | -0.14 | -0.20 | 0.14 | 0.59 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.60 | 0.04% | 1.03% | 8.2% |
| 2 | 0.26 | 0.61 | 0.56% | 0.53% | 4.2% |
| 5 | 0.33 | 0.63 | 0.72% | 0.41% | 3.2% |
| 10 | 0.38 | 0.66 | 0.83% | 0.35% | 2.8% |
| 20 | 0.44 | 0.70 | 0.94% | 0.31% | 2.5% |
| 40 | 0.50 | 0.76 | 1.06% | 0.29% | 2.3% |
| 60 | 0.54 | 0.79 | 1.13% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.47 | 0.47 | 0.48 | 0.48 | 0.49 | 0.49 | 0.49 | 0.49 | 0.50 | 0.49 | 0.48 | 0.49 | 0.49 | 0.50 | 0.50 | 0.50 | 0.51 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.90 | 1.61 | 1.21 | 0.56 | 1.90 | 1.61 |
| 2013 | 0.38 | 1.78 | 1.43 | 1.42 | 0.55 | 1.78 | 1.43 |
| 2014 | 0.37 | 0.98 | 0.61 | 1.19 | 0.28 | 0.98 | 0.61 |
| 2015 | 0.98 | 1.29 | 1.02 | 1.51 | 0.89 | 1.29 | 1.02 |
| 2016 | 0.12 | 1.23 | 0.94 | 1.49 | 0.76 | 1.23 | 0.94 |
| 2017 | 0.32 | 1.00 | 0.70 | 1.09 | 0.36 | 1.00 | 0.70 |
| 2018 | 1.30 | 2.32 | 2.07 | 2.19 | 1.61 | 2.32 | 2.07 |
| 2019 | 0.28 | -0.62 | -0.82 | -0.25 | -0.80 | -0.62 | -0.82 |
| 2020 | 0.18 | -0.09 | -0.30 | -1.07 | -1.45 | -0.09 | -0.30 |
| 2021 | 0.22 | 0.05 | -0.16 | -0.19 | -0.75 | 0.05 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: 3% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.66% against 1.66%).
- Against the market: long side 0.59% a year (Sharpe 0.49), short side 1.07% (Sharpe 0.93; positive = its names lagged the market); long share 36%. Raw: long 8.46%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.05% | 0.96 | 0.43 |
| mid | 29% | 0.48% | 0.50 | 0.32 |
| high | 8% | 0.14% | 0.13 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.044% | 2.7% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.035% | 2.1% | 903 |
| MRNA@2018-12-07 | MRNA | -0.033% | -2.0% | 525 |
| NEOG@2004-01-02 | NEOG | 0.032% | 1.9% | 2517 |
| TDOC@2015-07-01 | TDOC | 0.031% | 1.9% | 1342 |
| LPSN@2004-01-02 | LPSN | 0.030% | 1.8% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.029% | 1.8% | 2517 |
| WOR@2004-01-02 | WOR | 0.029% | 1.7% | 2517 |
| DW@2004-01-02 | LCII | 0.028% | 1.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.028% | 1.7% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2815% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00170 | 146.0% | -0.2478% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00095 | 170.8% | -0.1620% | -1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00200 | 74.3% | -0.1489% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00099 | 140.1% | 0.1387% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1324% | -0.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00145 | 91.1% | -0.1320% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1291% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00113 | 103.9% | -0.1169% | -0.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00131 | -81.2% | 0.1065% | 0.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.27% against 1.32%).
- Against the market: long side 0.52% a year (Sharpe 0.44), short side 0.78% (Sharpe 0.65; positive = its names lagged the market); long share 40%. Raw: long 8.40%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.68% | 0.64 | 0.42 |
| mid | 40% | 0.53% | 0.57 | 0.33 |
| high | 8% | 0.11% | 0.10 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.035% | 2.7% | 2517 |
| EDIT@2016-02-03 | EDIT | -0.033% | -2.5% | 1219 |
| CONN@2004-01-02 | CONN | 0.033% | 2.5% | 1970 |
| ENPH@2012-03-30 | ENPH | 0.030% | 2.3% | 989 |
| WOR@2004-01-02 | WOR | 0.030% | 2.2% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.028% | 2.1% | 903 |
| DW@2004-01-02 | LCII | 0.028% | 2.1% | 2517 |
| SPTN@2004-01-02 | SPTN | -0.028% | -2.1% | 2517 |
| CAND@2004-01-02 | ICON | 0.027% | 2.1% | 1469 |
| BE@2018-07-25 | BE | 0.027% | 2.0% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00154 | 171.6% | -0.2649% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00147 | 146.0% | -0.2148% | -1.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00219 | 74.3% | -0.1628% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00147 | -87.3% | -0.1285% | -1.0% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00138 | 91.1% | -0.1261% | -1.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00146 | -74.4% | -0.1084% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00089 | 120.1% | 0.1064% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1054% | 0.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00100 | 103.9% | -0.1043% | -0.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00123 | 82.2% | -0.1009% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.46 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **18,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
