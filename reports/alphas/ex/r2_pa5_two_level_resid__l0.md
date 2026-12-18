# r2_pa5_two_level_resid__l0

PA5 with lambda 0: the specific leg alone (fade the part of the residual its cluster does not explain).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 13.2% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 1.15% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.92 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.99 | 0.90 |
| residual Sharpe after momentum and reversal | 1.02 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.96 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.36 | -0.23 |
| P&L t-stat, gross, unsmoothed | 2.22 | 1.95 |
| Sharpe, gross, best-net half-life | 0.93 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.15 | **1.02** | -0.12 | 0.53 | 0.59 |
| unsmoothed (h0) | 0.99 | 0.65 | -0.01 | 0.60 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | -0.02 | -0.11 | 0.07 | 0.26 | -0.46 | -0.48 | -0.11 | -0.32 | 0.21 | 0.31 | 0.20 | 0.22 | -0.08 | 0.60 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.99 | -5.12% | 7.37% | 58.5% |
| 2 | -0.62 | 1.10 | -1.58% | 4.15% | 33.0% |
| 5 | -0.07 | 1.15 | -0.18% | 2.99% | 23.7% |
| 10 | 0.21 | 1.12 | 0.58% | 2.25% | 17.9% |
| 20 | 0.26 | 0.93 | 0.74% | 1.67% | 13.2% |
| 40 | 0.16 | 0.66 | 0.50% | 1.26% | 10.0% |
| 60 | 0.08 | 0.50 | 0.27% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.01 | 0.02 | -0.02 | -0.04 | -0.05 | 0.01 | 0.05 | 0.09 | 0.10 | 0.09 | 0.05 | 0.02 | -0.02 | -0.06 | -0.03 | -0.13 | -0.22 | -0.18 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.34 | 0.28 | 3.07 | -2.95 | 2.68 | 1.79 |
| 2013 | 0.02 | 0.91 | -1.53 | 1.82 | -5.11 | 0.27 | -0.82 |
| 2014 | -0.07 | 1.75 | -0.23 | 0.54 | -4.48 | 1.16 | 0.05 |
| 2015 | -0.05 | 0.17 | -1.60 | 0.72 | -4.34 | -0.84 | -1.62 |
| 2016 | -0.56 | 1.96 | 0.07 | -0.50 | -5.25 | 2.52 | 1.61 |
| 2017 | 0.29 | 0.78 | -1.62 | 1.63 | -5.03 | 0.41 | -0.66 |
| 2018 | 0.05 | 0.15 | -1.81 | 1.51 | -3.64 | -0.89 | -1.75 |
| 2019 | -0.62 | 0.80 | -1.05 | -0.92 | -6.09 | 1.41 | 0.56 |
| 2020 | 0.21 | 1.63 | 1.12 | 1.81 | 0.58 | 1.45 | 1.14 |
| 2021 | -0.06 | 2.16 | 0.97 | 1.43 | -1.49 | 1.34 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.15

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 3.12% against 3.05%).
- Against the market: long side 1.57% a year (Sharpe 1.07), short side 1.49% (Sharpe 1.12; positive = its names lagged the market); long share 51%. Raw: long 9.44%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.44% | 0.42 | 0.33 |
| mid | 43% | 1.32% | 1.19 | 0.33 |
| high | 43% | 1.30% | 1.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.034% | 1.1% | 1932 |
| MGNX@2013-10-10 | MGNX | 0.033% | 1.1% | 1409 |
| BTE@2006-03-27 | BTE | -0.030% | -1.0% | 943 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.0% | 2502 |
| UAUA@2006-02-02 | UAL | 0.029% | 1.0% | 2517 |
| PCR@2004-01-02 | TPC | 0.026% | 0.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.8% | 886 |
| TGI@2004-01-02 | TGI | 0.024% | 0.8% | 2517 |
| PCG@2004-01-02 | PCG | 0.024% | 0.8% | 2416 |
| X@2004-01-02 | X | -0.023% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1833% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00161 | 112.4% | -0.1806% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00215 | 74.6% | 0.1604% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1480% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1343% | 0.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00167 | -75.9% | 0.1270% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00106 | 120.1% | -0.1269% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1230% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00128 | 95.1% | -0.1216% | -0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00137 | 83.0% | 0.1136% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.99

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.51% against 2.50%).
- Against the market: long side 1.27% a year (Sharpe 0.93), short side 1.24% (Sharpe 0.96; positive = its names lagged the market); long share 51%. Raw: long 9.15%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.46% | 0.46 | 0.33 |
| mid | 39% | 0.98% | 0.88 | 0.33 |
| high | 42% | 1.05% | 0.99 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.032% | -1.3% | 1338 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.2% | 1399 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.1% | 876 |
| BAS@2005-12-09 | BAS | 0.027% | 1.1% | 1279 |
| GCO@2004-01-02 | GCO | 0.027% | 1.1% | 2453 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.1% | 2365 |
| VECO@2004-01-02 | VECO | 0.026% | 1.1% | 2517 |
| CLF@2004-01-02 | CLF | -0.026% | -1.0% | 2029 |
| TEX@2004-01-02 | TEX | 0.026% | 1.0% | 2517 |
| BZH@2004-01-02 | BZH | 0.026% | 1.0% | 2184 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1495% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1379% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00079 | 168.1% | 0.1326% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1228% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00118 | 95.1% | -0.1124% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00093 | 119.6% | 0.1109% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00085 | 121.7% | 0.1040% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00085 | 112.4% | -0.0950% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00092 | 99.8% | 0.0917% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00112 | 81.1% | -0.0907% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **5,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
