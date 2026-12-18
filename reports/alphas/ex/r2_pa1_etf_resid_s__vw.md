# r2_pa1_etf_resid_s__vw

PA1 on VWAP-to-VWAP returns of stocks and ETFs (e).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.92 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.25 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 1.10% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.98 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 1.03 | 0.86 |
| residual Sharpe after momentum and reversal | 0.92 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.02 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 1.76 | 1.91 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.22 |
| Sharpe, gross, best-net half-life | 1.16 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.45 |
| best-net half-life | 10 | 20 |
| style R² | 0.29 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **0.92** | 0.00 | 0.28 | 0.30 |
| unsmoothed (h0) | 1.03 | 0.63 | 0.04 | 0.48 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.05 | -0.10 | 0.05 | 0.23 | 0.00 | -0.43 | 0.11 | -0.20 | 0.02 | 0.13 | 0.07 | 0.08 | 0.03 | 0.29 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 1.03 | -1.40% | 3.60% | 28.6% |
| 2 | 0.19 | 1.17 | 0.41% | 1.79% | 14.2% |
| 5 | 0.40 | 1.20 | 0.77% | 1.31% | 10.4% |
| 10 | 0.44 | 1.16 | 0.83% | 1.08% | 8.6% |
| 20 | 0.41 | 1.04 | 0.78% | 0.94% | 7.4% |
| 40 | 0.33 | 0.87 | 0.66% | 0.82% | 6.5% |
| 60 | 0.28 | 0.76 | 0.58% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.21 | 0.19 | 0.21 | 0.18 | 0.18 | 0.14 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.10 | 0.08 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.04 | 0.79 | 2.10 | -1.14 | 2.23 | 1.23 |
| 2013 | 0.10 | -0.71 | -2.23 | -0.11 | -3.86 | -0.64 | -1.92 |
| 2014 | 0.29 | -0.21 | -1.30 | -0.19 | -2.75 | -0.58 | -1.46 |
| 2015 | 0.17 | -0.22 | -1.34 | 1.24 | -1.57 | -0.69 | -1.61 |
| 2016 | 0.31 | 1.95 | 0.95 | 1.34 | -1.06 | 2.05 | 1.19 |
| 2017 | 0.15 | 0.90 | -0.41 | 0.27 | -2.96 | 1.12 | 0.02 |
| 2018 | 0.06 | 0.91 | -0.23 | 1.39 | -1.40 | 0.47 | -0.50 |
| 2019 | -0.22 | 1.55 | 0.53 | -0.02 | -2.52 | 1.84 | 0.95 |
| 2020 | 0.44 | 2.33 | 1.93 | 2.14 | 1.43 | 2.32 | 1.95 |
| 2021 | 0.33 | 2.03 | 1.34 | 1.44 | -0.04 | 1.95 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 51% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.36% against 2.32%).
- Against the market: long side 1.11% a year (Sharpe 1.12), short side 1.22% (Sharpe 1.17; positive = its names lagged the market); long share 48%. Raw: long 8.98%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.68% | 0.81 | 0.33 |
| mid | 37% | 0.85% | 0.97 | 0.33 |
| high | 34% | 0.79% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -1.6% | 1993 |
| TGI@2004-01-02 | TGI | 0.035% | 1.5% | 2502 |
| FOSL@2004-01-02 | FOSL | -0.026% | -1.1% | 2049 |
| GKOS@2015-06-25 | GKOS | 0.025% | 1.1% | 1333 |
| LL@2007-11-09 | LL | 0.025% | 1.1% | 2024 |
| HRTX@2014-01-23 | HRTX | 0.024% | 1.1% | 1616 |
| SEDG@2015-03-26 | SEDG | 0.024% | 1.1% | 1441 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.0% | 1796 |
| INSM@2004-01-02 | INSM | 0.022% | 1.0% | 2055 |
| VPRT@2005-09-30 | CMPR | 0.022% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3366% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2080% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1553% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 130.4% | 0.1543% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1432% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1273% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00067 | 170.8% | 0.1143% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00081 | 140.1% | 0.1139% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00097 | 112.2% | -0.1090% | -0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00124 | 85.8% | -0.1067% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.51% against 2.45%).
- Against the market: long side 1.36% a year (Sharpe 1.16), short side 1.09% (Sharpe 0.83; positive = its names lagged the market); long share 56%. Raw: long 9.24%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.69% | 0.74 | 0.33 |
| mid | 38% | 0.92% | 0.90 | 0.33 |
| high | 34% | 0.83% | 0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.032% | 1.3% | 2460 |
| ITCI@2014-01-31 | ITCI | -0.030% | -1.2% | 1533 |
| LL@2007-11-09 | LL | 0.029% | 1.2% | 1972 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.1% | 1677 |
| OAS@2010-06-17 | OAS | -0.026% | -1.1% | 1810 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.1% | 1421 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.1% | 1616 |
| GBX@2004-01-02 | GBX | 0.024% | 1.0% | 2502 |
| TDSC@2004-01-02 | DDD | -0.024% | -1.0% | 2338 |
| ICPT@2012-10-11 | ICPT | -0.024% | -1.0% | 1928 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2599% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1639% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1594% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1493% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00083 | 170.8% | 0.1415% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00111 | 121.7% | 0.1350% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1200% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1184% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00104 | 108.0% | -0.1127% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1015% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.10 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **8,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
