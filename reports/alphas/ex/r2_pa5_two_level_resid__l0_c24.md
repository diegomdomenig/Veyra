# r2_pa5_two_level_resid__l0_c24

__l0 (specific leg alone) with clusters of about 24 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 13.3% |
| cost-model cost a year | 3.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.12% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.92 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.00 | 0.91 |
| residual Sharpe after momentum and reversal | 1.01 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.96 |
| rank IC x 100 | -0.04 | -0.02 |
| IC t-stat | -0.33 | -0.18 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.97 |
| Sharpe, gross, best-net half-life | 0.92 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.14 | **1.01** | -0.12 | 0.53 | 0.60 |
| unsmoothed (h0) | 1.00 | 0.67 | -0.01 | 0.60 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | -0.03 | -0.10 | 0.07 | 0.26 | -0.46 | -0.48 | -0.12 | -0.31 | 0.21 | 0.31 | 0.21 | 0.23 | -0.07 | 0.60 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | 1.00 | -5.09% | 7.38% | 58.6% |
| 2 | -0.62 | 1.09 | -1.59% | 4.15% | 33.0% |
| 5 | -0.06 | 1.14 | -0.17% | 2.98% | 23.7% |
| 10 | 0.21 | 1.11 | 0.58% | 2.25% | 17.8% |
| 20 | 0.26 | 0.92 | 0.74% | 1.67% | 13.3% |
| 40 | 0.16 | 0.64 | 0.51% | 1.26% | 10.0% |
| 60 | 0.08 | 0.49 | 0.27% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | 0.02 | -0.03 | -0.04 | -0.05 | 0.02 | 0.05 | 0.10 | 0.09 | 0.09 | 0.04 | 0.02 | -0.03 | -0.06 | -0.03 | -0.13 | -0.22 | -0.18 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.30 | 0.27 | 3.13 | -2.81 | 2.59 | 1.72 |
| 2013 | 0.03 | 0.84 | -1.59 | 1.89 | -4.94 | 0.24 | -0.84 |
| 2014 | -0.08 | 1.81 | -0.15 | 0.59 | -4.35 | 1.22 | 0.12 |
| 2015 | -0.10 | 0.14 | -1.62 | 0.61 | -4.37 | -0.87 | -1.66 |
| 2016 | -0.54 | 1.81 | -0.06 | -0.49 | -5.18 | 2.30 | 1.39 |
| 2017 | 0.31 | 0.76 | -1.59 | 1.83 | -4.84 | 0.41 | -0.64 |
| 2018 | 0.13 | 0.15 | -1.77 | 1.68 | -3.44 | -0.89 | -1.72 |
| 2019 | -0.65 | 0.78 | -1.03 | -1.05 | -6.07 | 1.48 | 0.66 |
| 2020 | 0.16 | 1.58 | 1.07 | 1.81 | 0.58 | 1.36 | 1.05 |
| 2021 | -0.02 | 2.34 | 1.18 | 1.35 | -1.53 | 1.60 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.14

- Top 1% of name-days: 78% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.12% against 3.07%).
- Against the market: long side 1.64% a year (Sharpe 1.11), short side 1.43% (Sharpe 1.06; positive = its names lagged the market); long share 53%. Raw: long 9.51%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.44% | 0.43 | 0.33 |
| mid | 44% | 1.36% | 1.22 | 0.33 |
| high | 41% | 1.27% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.035% | 1.1% | 1409 |
| INSM@2004-01-02 | INSM | 0.034% | 1.1% | 1932 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.1% | 2517 |
| BTE@2006-03-27 | BTE | -0.029% | -0.9% | 943 |
| UAUA@2006-02-02 | UAL | 0.026% | 0.8% | 2517 |
| X@2004-01-02 | X | -0.026% | -0.8% | 2517 |
| TDSC@2004-01-02 | DDD | -0.025% | -0.8% | 2328 |
| PCG@2004-01-02 | PCG | 0.025% | 0.8% | 2502 |
| DSW@2005-06-29 | DBI | 0.024% | 0.8% | 2075 |
| TGI@2004-01-02 | TGI | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2181% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1865% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00157 | 112.4% | -0.1760% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00214 | 74.6% | 0.1594% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1468% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1393% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1384% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00167 | -75.9% | 0.1270% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1241% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00130 | 95.1% | -0.1236% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.53% against 2.54%).
- Against the market: long side 1.30% a year (Sharpe 0.95), short side 1.24% (Sharpe 0.95; positive = its names lagged the market); long share 51%. Raw: long 9.18%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.45% | 0.44 | 0.33 |
| mid | 43% | 1.10% | 0.98 | 0.33 |
| high | 39% | 0.99% | 0.92 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.032% | -1.3% | 1338 |
| MGNX@2013-10-10 | MGNX | 0.032% | 1.3% | 1399 |
| GCO@2004-01-02 | GCO | 0.029% | 1.1% | 2517 |
| BAS@2005-12-09 | BAS | 0.028% | 1.1% | 1279 |
| SGMS@2004-01-02 | SGMS | -0.028% | -1.1% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.1% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.0% | 901 |
| TEX@2004-01-02 | TEX | 0.026% | 1.0% | 2517 |
| VECO@2004-01-02 | VECO | 0.026% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1624% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1531% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1492% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1268% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00074 | 168.1% | 0.1244% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00093 | 119.6% | 0.1110% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00132 | 81.1% | -0.1068% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00111 | 95.1% | -0.1056% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1054% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00094 | 99.8% | 0.0936% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | 0.00 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **11,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
