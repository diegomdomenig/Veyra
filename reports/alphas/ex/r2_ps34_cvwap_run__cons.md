# r2_ps34_cvwap_run__cons

Main times the same-side consistency of the 5 days (|sum of signs| / days): runs count fully, alternating days fade.

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 12.1% |
| cost-model cost a year | 3.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.58% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.04 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.18 | 0.91 |
| residual Sharpe after momentum and reversal | 1.02 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.06 |
| rank IC x 100 | 0.04 | 0.11 |
| IC t-stat | 0.33 | 0.71 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.33 |
| Sharpe, gross, best-net half-life | 0.68 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.07 |
| best-net half-life | 20 | 10 |
| style R² | 0.49 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.24 | **1.02** | -0.03 | 0.48 | 0.60 |
| unsmoothed (h0) | 1.18 | 0.91 | -0.02 | 0.48 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | 0.02 | -0.11 | 0.05 | 0.30 | -0.37 | -0.45 | -0.18 | -0.22 | 0.20 | 0.29 | 0.23 | 0.22 | -0.09 | 0.49 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.35 | 1.18 | -5.56% | 8.10% | 64.3% |
| 2 | -0.73 | 1.24 | -1.68% | 4.27% | 33.9% |
| 5 | -0.25 | 1.13 | -0.57% | 2.93% | 23.2% |
| 10 | -0.06 | 0.96 | -0.13% | 2.13% | 16.9% |
| 20 | -0.05 | 0.68 | -0.12% | 1.53% | 12.1% |
| 40 | -0.13 | 0.39 | -0.33% | 1.11% | 8.8% |
| 60 | -0.17 | 0.26 | -0.47% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.11 | 0.06 | -0.03 | 0.01 | 0.01 | -0.10 | 0.01 | -0.01 | 0.08 | 0.17 | 0.11 | 0.05 | 0.04 | 0.03 | -0.04 | -0.14 | -0.12 | -0.21 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.63 | -2.55 | 1.47 | -4.33 | 1.39 | 0.40 |
| 2013 | 0.24 | 2.17 | -1.87 | 2.89 | -4.43 | 0.54 | -0.78 |
| 2014 | -0.16 | 1.07 | -1.50 | -0.15 | -5.00 | 0.25 | -0.75 |
| 2015 | 0.37 | 1.72 | -0.63 | 2.36 | -2.27 | -0.62 | -1.33 |
| 2016 | -0.35 | 0.49 | -2.15 | 0.55 | -3.94 | 0.41 | -0.65 |
| 2017 | 0.20 | 0.91 | -2.06 | 1.07 | -4.71 | 0.47 | -0.45 |
| 2018 | -0.07 | -0.30 | -3.39 | 0.29 | -5.31 | -0.57 | -1.43 |
| 2019 | -0.42 | 0.84 | -1.88 | -0.66 | -6.07 | 1.71 | 0.90 |
| 2020 | 0.56 | 2.07 | 1.14 | 2.47 | 0.87 | 1.04 | 0.64 |
| 2021 | -0.10 | 2.38 | 0.64 | 1.25 | -1.93 | 1.87 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.24

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.83% against 2.85%).
- Against the market: long side 1.75% a year (Sharpe 1.37), short side 1.10% (Sharpe 0.96; positive = its names lagged the market); long share 62%. Raw: long 9.63%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.73% | 0.65 | 0.34 |
| mid | 44% | 1.27% | 1.17 | 0.34 |
| high | 30% | 0.85% | 0.81 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.053% | -1.9% | 2328 |
| WRLD@2004-01-02 | WRLD | 0.038% | 1.3% | 2517 |
| CZR@2012-02-08 |  | -0.038% | -1.3% | 1823 |
| PBYI@2012-10-19 | PBYI | -0.033% | -1.2% | 1951 |
| PCR@2004-01-02 | TPC | 0.033% | 1.2% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.033% | -1.1% | 695 |
| ONCE@2015-01-30 |  | -0.028% | -1.0% | 982 |
| SIG@2004-11-16 | SIG | 0.028% | 1.0% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 0.9% | 2331 |
| TGI@2004-01-02 | TGI | 0.026% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00153 | 199.7% | -0.3049% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00142 | 171.6% | 0.2438% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00112 | 170.8% | 0.1921% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00131 | 120.1% | -0.1576% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1498% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1463% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00130 | 109.7% | 0.1423% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1383% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1330% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00159 | 81.1% | -0.1290% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.75% against 2.78%).
- Against the market: long side 1.65% a year (Sharpe 1.26), short side 1.13% (Sharpe 0.97; positive = its names lagged the market); long share 59%. Raw: long 9.54%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.80% | 0.72 | 0.34 |
| mid | 46% | 1.28% | 1.15 | 0.34 |
| high | 25% | 0.71% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.037% | 1.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.036% | -1.3% | 2327 |
| CZR@2012-02-08 |  | -0.033% | -1.2% | 1819 |
| BAS@2005-12-09 | BAS | 0.027% | 1.0% | 1383 |
| LAZ@2005-05-05 | LAZ | 0.026% | 0.9% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.025% | 0.9% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.025% | 0.9% | 1740 |
| RAD@2004-01-02 | RAD | -0.025% | -0.9% | 1488 |
| HOLI@2008-08-01 | HOLI | 0.024% | 0.9% | 2390 |
| VPRT@2005-09-30 | CMPR | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2252% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2140% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1667% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1637% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00093 | 170.8% | 0.1584% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00158 | 95.2% | -0.1501% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1289% | 0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00186 | 67.9% | -0.1262% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00075 | 168.1% | 0.1255% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1213% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.17 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **81,223**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
