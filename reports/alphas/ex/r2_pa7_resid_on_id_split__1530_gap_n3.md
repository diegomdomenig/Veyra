# r2_pa7_resid_on_id_split__1530_gap_n3

__1530_gap with a 3-session intraday leg.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.35 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.41 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 18.3% |
| cost-model cost a year | 5.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / 1.27% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.18 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.18 | 1.02 |
| residual Sharpe after momentum and reversal | 1.35 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.23 |
| rank IC x 100 | 0.37 | 0.39 |
| IC t-stat | 2.83 | 2.86 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.84 |
| Sharpe, gross, best-net half-life | 1.05 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.27 |
| best-net half-life | 20 | 20 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.36 | **1.35** | -0.02 | 0.71 | 0.73 |
| unsmoothed (h0) | 1.18 | 0.89 | 0.00 | 0.51 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | -0.00 | -0.11 | 0.10 | 0.26 | -0.37 | -0.65 | -0.07 | -0.30 | 0.17 | 0.29 | 0.18 | 0.20 | -0.04 | 0.68 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.92 | 1.18 | -8.04% | 11.05% | 87.7% |
| 2 | -0.70 | 1.36 | -2.19% | 6.18% | 49.1% |
| 5 | -0.03 | 1.36 | -0.10% | 4.27% | 33.9% |
| 10 | 0.24 | 1.29 | 0.77% | 3.14% | 24.9% |
| 20 | 0.25 | 1.05 | 0.81% | 2.30% | 18.3% |
| 40 | 0.11 | 0.71 | 0.36% | 1.71% | 13.5% |
| 60 | 0.01 | 0.52 | 0.03% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.06 | -0.08 | 0.01 | 0.03 | 0.01 | 0.05 | -0.05 | -0.14 | 0.03 | 0.08 | 0.18 | 0.03 | -0.01 | -0.06 | 0.01 | 0.02 | -0.06 | -0.11 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.89 | -1.45 | 2.25 | -6.31 | 2.51 | 1.31 |
| 2013 | -0.02 | 1.82 | -3.22 | 0.35 | -8.79 | 0.94 | -0.54 |
| 2014 | 0.23 | 1.09 | -2.38 | 0.24 | -6.86 | 0.61 | -0.66 |
| 2015 | 0.55 | 1.68 | -1.96 | 1.42 | -6.16 | -0.11 | -1.15 |
| 2016 | 0.28 | 1.23 | -2.12 | 2.06 | -4.08 | 2.07 | 0.89 |
| 2017 | 0.74 | 2.81 | -1.85 | 2.76 | -6.14 | 1.21 | -0.21 |
| 2018 | 0.39 | 2.05 | -1.78 | 2.25 | -4.94 | -0.69 | -1.80 |
| 2019 | 0.16 | -0.16 | -3.75 | -0.03 | -7.02 | 1.03 | -0.09 |
| 2020 | 1.01 | 2.21 | 1.36 | 2.18 | 0.46 | 1.63 | 1.27 |
| 2021 | 0.02 | 1.11 | -0.64 | 0.35 | -3.04 | 1.79 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.36

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 4.21% against 4.24%).
- Against the market: long side 2.41% a year (Sharpe 1.42), short side 1.84% (Sharpe 1.19; positive = its names lagged the market); long share 57%. Raw: long 10.29%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.42% | 1.17 | 0.32 |
| mid | 38% | 1.63% | 1.23 | 0.34 |
| high | 28% | 1.20% | 0.95 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.035% | -0.8% | 1340 |
| KOP@2006-02-01 | KOP | 0.032% | 0.8% | 2505 |
| BTE@2006-03-27 | BTE | -0.029% | -0.7% | 943 |
| INSM@2004-01-02 | INSM | 0.028% | 0.7% | 1992 |
| SUPN@2012-05-01 | SUPN | 0.028% | 0.7% | 1595 |
| SPPI@2004-01-02 | SPPI | 0.027% | 0.6% | 1550 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.6% | 1613 |
| BZH@2004-01-02 | BZH | 0.027% | 0.6% | 2246 |
| SGMS@2004-01-02 | SGMS | -0.027% | -0.6% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.026% | 0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2065% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00142 | 119.6% | 0.1698% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00112 | 145.0% | 0.1624% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1556% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00159 | 95.1% | -0.1510% | -0.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00165 | 77.5% | 0.1281% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00113 | 112.4% | -0.1272% | -0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00113 | 109.7% | 0.1241% | 0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00117 | 103.9% | 0.1213% | 0.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00068 | 171.6% | 0.1174% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.29% against 3.26%).
- Against the market: long side 1.67% a year (Sharpe 1.14), short side 1.60% (Sharpe 1.14; positive = its names lagged the market); long share 51%. Raw: long 9.55%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 1.68% | 1.52 | 0.32 |
| mid | 34% | 1.09% | 0.87 | 0.34 |
| high | 15% | 0.49% | 0.44 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.037% | 1.1% | 2517 |
| OMER@2009-10-08 | OMER | -0.037% | -1.1% | 1700 |
| CWEI@2004-01-02 |  | -0.032% | -1.0% | 1336 |
| WNC@2004-01-02 | WNC | 0.031% | 1.0% | 2477 |
| ASPS@2009-08-10 | ASPS | -0.030% | -0.9% | 2125 |
| NVAX@2004-01-02 | NVAX | -0.027% | -0.8% | 793 |
| CROX@2006-02-08 | CROX | 0.027% | 0.8% | 2517 |
| HNI@2004-01-02 | HNI | 0.027% | 0.8% | 2517 |
| MTRX@2004-01-02 | MTRX | 0.026% | 0.8% | 2181 |
| TRGP@2010-12-07 | TRGP | -0.026% | -0.8% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2247% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1370% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1322% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00103 | 124.5% | 0.1281% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1165% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1154% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00083 | 130.0% | -0.1073% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1060% | -0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00116 | 89.7% | -0.1040% | -0.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00111 | 92.6% | 0.1028% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.27 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **22,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
