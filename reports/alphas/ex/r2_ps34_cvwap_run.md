# r2_ps34_cvwap_run

Minus 2^(-j/3) over the 5 newest full days (close panel) of the industry-relative ln(close/VWAP) over sigma_id (catalogue main).

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.10 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.31 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.88% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.07 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 0.93 |
| residual Sharpe after momentum and reversal | 1.10 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.09 |
| rank IC x 100 | 0.07 | 0.14 |
| IC t-stat | 0.61 | 0.90 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.37 |
| Sharpe, gross, best-net half-life | 0.99 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.48 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.28 | **1.10** | -0.02 | 0.49 | 0.61 |
| unsmoothed (h0) | 1.22 | 0.98 | -0.02 | 0.49 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.28 | 0.04 | -0.10 | 0.05 | 0.29 | -0.21 | -0.57 | -0.09 | -0.19 | 0.12 | 0.23 | 0.18 | 0.17 | -0.02 | 0.48 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.24 | 1.22 | -5.41% | 8.12% | 64.4% |
| 2 | -0.65 | 1.28 | -1.51% | 4.26% | 33.8% |
| 5 | -0.19 | 1.18 | -0.44% | 2.94% | 23.3% |
| 10 | -0.02 | 0.99 | -0.05% | 2.14% | 17.0% |
| 20 | -0.03 | 0.70 | -0.07% | 1.55% | 12.3% |
| 40 | -0.11 | 0.42 | -0.29% | 1.13% | 8.9% |
| 60 | -0.15 | 0.29 | -0.42% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.13 | 0.08 | -0.01 | 0.01 | 0.01 | -0.10 | 0.01 | -0.01 | 0.09 | 0.20 | 0.12 | 0.07 | 0.04 | 0.04 | -0.04 | -0.13 | -0.12 | -0.21 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.93 | -2.25 | 1.73 | -4.05 | 1.45 | -0.11 |
| 2013 | 0.27 | 2.11 | -1.87 | 2.86 | -4.40 | 0.89 | -1.07 |
| 2014 | -0.14 | 1.09 | -1.42 | -0.17 | -4.93 | 0.58 | -0.76 |
| 2015 | 0.39 | 1.58 | -0.74 | 2.19 | -2.35 | 0.17 | -0.93 |
| 2016 | -0.31 | 0.48 | -2.10 | 0.65 | -3.72 | 0.37 | -1.01 |
| 2017 | 0.25 | 1.03 | -1.88 | 1.24 | -4.45 | 0.59 | -0.80 |
| 2018 | -0.01 | -0.05 | -3.16 | 0.54 | -4.99 | -0.25 | -1.63 |
| 2019 | -0.44 | 0.82 | -1.89 | -0.61 | -5.96 | 2.02 | 0.78 |
| 2020 | 0.65 | 2.20 | 1.28 | 2.62 | 1.05 | 1.50 | 0.98 |
| 2021 | -0.15 | 2.30 | 0.61 | 1.05 | -2.02 | 2.33 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.28

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.97% against 3.00%).
- Against the market: long side 1.82% a year (Sharpe 1.39), short side 1.18% (Sharpe 1.02; positive = its names lagged the market); long share 61%. Raw: long 9.70%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.80% | 0.71 | 0.34 |
| mid | 44% | 1.33% | 1.21 | 0.34 |
| high | 29% | 0.88% | 0.82 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.047% | -1.6% | 2328 |
| CZR@2012-02-08 |  | -0.038% | -1.3% | 1823 |
| WRLD@2004-01-02 | WRLD | 0.036% | 1.2% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.034% | -1.1% | 695 |
| PCR@2004-01-02 | TPC | 0.032% | 1.1% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.032% | -1.1% | 1951 |
| SIG@2004-11-16 | SIG | 0.029% | 1.0% | 2517 |
| ONCE@2015-01-30 |  | -0.029% | -1.0% | 982 |
| TGI@2004-01-02 | TGI | 0.027% | 0.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 0.9% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00125 | 199.7% | -0.2501% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00138 | 171.6% | 0.2364% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1807% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1573% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00128 | 120.1% | -0.1535% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00087 | 168.1% | 0.1459% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00131 | 109.7% | 0.1441% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1406% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00165 | 81.1% | -0.1339% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1331% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.92% against 2.96%).
- Against the market: long side 1.71% a year (Sharpe 1.25), short side 1.26% (Sharpe 1.05; positive = its names lagged the market); long share 58%. Raw: long 9.59%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.88% | 0.78 | 0.34 |
| mid | 46% | 1.37% | 1.20 | 0.34 |
| high | 24% | 0.71% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.036% | -1.2% | 2327 |
| CZR@2012-02-08 |  | -0.035% | -1.2% | 1819 |
| PCR@2004-01-02 | TPC | 0.035% | 1.2% | 2517 |
| BAS@2005-12-09 | BAS | 0.028% | 1.0% | 1383 |
| GME@2004-01-02 | GME | -0.027% | -0.9% | 2285 |
| FLXN@2014-02-12 |  | 0.027% | 0.9% | 1231 |
| LAZ@2005-05-05 | LAZ | 0.027% | 0.9% | 2517 |
| WATT@2014-03-28 | WATT | 0.026% | 0.9% | 669 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.8% | 901 |
| WTW@2004-01-02 | WW | -0.025% | -0.8% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2764% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1902% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1806% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1634% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00074 | 193.5% | 0.1429% | 0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00152 | 92.7% | -0.1411% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1395% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1367% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1341% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1320% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.21 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **80,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
