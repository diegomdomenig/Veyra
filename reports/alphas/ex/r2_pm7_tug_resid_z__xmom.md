# r2_pm7_tug_resid_z__xmom

Main with the total-return 12-1 T-stat regressed out each day (PM6 __xmom's twin).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | -0.15 |
| residual Sharpe after momentum and reversal | 0.80 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.20 |
| rank IC x 100 | 0.09 | 0.18 |
| IC t-stat | 1.20 | 1.58 |
| P&L t-stat, gross, unsmoothed | 1.28 | -0.42 |
| Sharpe, gross, best-net half-life | 0.72 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.80** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.45 | 0.53 | -0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.28 | 0.03 | -0.01 | -0.31 | -0.05 | 0.12 | -0.14 | 0.13 | 0.07 | 0.05 | 0.17 | 0.09 | -0.22 | 0.20 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.45 | -0.48% | 0.88% | 7.0% |
| 2 | -0.04 | 0.47 | -0.06% | 0.47% | 3.8% |
| 5 | 0.07 | 0.50 | 0.09% | 0.37% | 3.0% |
| 10 | 0.14 | 0.55 | 0.20% | 0.32% | 2.6% |
| 20 | 0.22 | 0.60 | 0.31% | 0.29% | 2.3% |
| 40 | 0.31 | 0.68 | 0.44% | 0.27% | 2.2% |
| 60 | 0.36 | 0.72 | 0.51% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.10 | 0.10 | 0.11 | 0.12 | 0.13 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.17 | 0.18 | 0.18 | 0.18 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.97 | 1.59 | 1.35 | 0.57 | 1.97 | 1.59 |
| 2013 | 0.06 | 1.83 | 1.37 | 1.20 | 0.18 | 1.83 | 1.37 |
| 2014 | 0.01 | 0.94 | 0.49 | 0.73 | -0.31 | 0.94 | 0.49 |
| 2015 | -0.10 | -0.30 | -0.68 | 0.12 | -0.72 | -0.30 | -0.68 |
| 2016 | 0.19 | 2.82 | 2.48 | 2.49 | 1.81 | 2.82 | 2.48 |
| 2017 | -0.23 | 0.40 | 0.00 | 0.68 | -0.27 | 0.40 | 0.00 |
| 2018 | 1.03 | 3.13 | 2.75 | 3.23 | 2.38 | 3.13 | 2.75 |
| 2019 | 0.31 | -0.61 | -0.98 | 0.52 | -0.30 | -0.61 | -0.98 |
| 2020 | -0.25 | -0.72 | -1.04 | -1.84 | -2.42 | -0.72 | -1.04 |
| 2021 | -0.32 | -1.01 | -1.34 | -1.93 | -2.72 | -1.01 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 38% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.00% against 1.03%).
- Against the market: long side 0.30% a year (Sharpe 0.38), short side 0.72% (Sharpe 0.88; positive = its names lagged the market); long share 29%. Raw: long 8.17%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.93% | 1.13 | 0.35 |
| mid | 19% | 0.19% | 0.25 | 0.33 |
| high | -9% | -0.09% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.045% | -4.3% | 525 |
| TGH@2007-10-10 | TGH | 0.039% | 3.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.039% | -3.8% | 985 |
| W@2014-10-02 | W | 0.035% | 3.4% | 1574 |
| CVNA@2017-04-28 | CVNA | 0.032% | 3.2% | 903 |
| MU@2004-01-02 | MU | -0.031% | -3.0% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.030% | 2.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.028% | -2.8% | 2328 |
| NVR@2004-01-02 | NVR | 0.028% | 2.8% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.028% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00145 | 171.6% | -0.2486% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00155 | 146.0% | -0.2268% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00081 | 199.7% | -0.1624% | -1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00130 | 103.9% | -0.1346% | -1.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00168 | 74.3% | -0.1245% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00129 | 91.1% | -0.1175% | -1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00123 | 87.3% | -0.1072% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00088 | 120.1% | 0.1054% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00044 | 230.9% | -0.1024% | -1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00124 | -81.2% | 0.1005% | 1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.63% against 0.65%).
- Against the market: long side 0.21% a year (Sharpe 0.26), short side 0.42% (Sharpe 0.52; positive = its names lagged the market); long share 33%. Raw: long 8.08%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.73% | 0.89 | 0.35 |
| mid | 36% | 0.24% | 0.30 | 0.33 |
| high | -49% | -0.32% | -0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.037% | -5.7% | 985 |
| TGH@2007-10-10 | TGH | 0.037% | 5.6% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.035% | -5.4% | 525 |
| TDSC@2004-01-02 | DDD | -0.031% | -4.7% | 2434 |
| W@2014-10-02 | W | 0.029% | 4.4% | 1574 |
| CVNA@2017-04-28 | CVNA | 0.028% | 4.3% | 903 |
| TSLA@2010-06-29 | TSLA | -0.027% | -4.2% | 2517 |
| MGG@2004-01-02 | MGM | -0.027% | -4.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.027% | -4.1% | 2328 |
| PENN@2004-01-02 | PENN | -0.025% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00143 | 146.0% | -0.2093% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2003% | -3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00080 | 199.7% | -0.1588% | -2.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00164 | 74.3% | -0.1220% | -1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00122 | 91.1% | -0.1114% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00097 | 112.4% | 0.1086% | 1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00104 | 103.9% | -0.1079% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00044 | 230.9% | 0.1017% | 1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00092 | 108.0% | -0.0992% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00072 | 130.0% | 0.0942% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.09 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **18,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
