# r2_sh60_ftd_persistence__fm10_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control: raw = -fm_10, the mean of fs over the 10 latest dates (about the latest file: dx_ftd_constraint's measure, on the shares at each date).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 13% / -29% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.03 |
| residual Sharpe after momentum and reversal | 0.47 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.24 |
| rank IC x 100 | 0.16 | 0.46 |
| IC t-stat | 2.15 | 3.63 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.10 |
| Sharpe, gross, best-net half-life | 0.44 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.47** | -0.07 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.23 | 0.24 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.02 | -0.42 | -0.05 | 0.17 | -0.66 | -0.12 | -0.09 | -0.04 | 0.13 | 0.12 | 0.20 | 0.32 | 0.17 | -0.22 | 0.61 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.23 | -1.44% | 1.53% | 12.1% |
| 2 | -0.79 | 0.28 | -1.25% | 1.45% | 11.5% |
| 5 | -0.54 | 0.28 | -0.94% | 1.18% | 9.3% |
| 10 | -0.28 | 0.32 | -0.53% | 0.89% | 7.0% |
| 20 | -0.03 | 0.39 | -0.07% | 0.64% | 5.1% |
| 40 | 0.10 | 0.43 | 0.23% | 0.48% | 3.8% |
| 60 | 0.14 | 0.44 | 0.33% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.17 | 0.17 | 0.18 | 0.20 | 0.18 | 0.18 | 0.17 | 0.17 | 0.17 | 0.15 | 0.14 | 0.14 | 0.12 | 0.10 | 0.08 | 0.08 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.42 | 1.06 | 1.18 | -0.09 | 1.42 | 1.06 |
| 2013 | 0.11 | 0.02 | -0.38 | 0.83 | -0.71 | 0.02 | -0.38 |
| 2014 | 0.56 | 2.19 | 1.80 | 3.50 | 2.02 | 2.19 | 1.80 |
| 2015 | 0.15 | 1.00 | 0.61 | 0.18 | -1.23 | 1.00 | 0.61 |
| 2016 | 0.67 | 2.72 | 2.39 | 2.34 | 1.09 | 2.72 | 2.39 |
| 2017 | 0.13 | 1.02 | 0.64 | 0.35 | -1.05 | 1.02 | 0.64 |
| 2018 | -0.11 | -0.40 | -0.77 | -0.22 | -1.65 | -0.40 | -0.77 |
| 2019 | 0.13 | 0.79 | 0.39 | 0.16 | -1.21 | 0.79 | 0.39 |
| 2020 | -0.55 | -2.31 | -2.52 | -2.71 | -3.60 | -2.31 | -2.52 |
| 2021 | 0.31 | 0.93 | 0.73 | -0.54 | -1.49 | 0.93 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -72% of the gross P&L (13% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.07% against 1.00%).
- Against the market: long side 0.73% a year (Sharpe 0.65), short side 0.25% (Sharpe 0.17; positive = its names lagged the market); long share 75%. Raw: long 8.60%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 260% | 2.60% | 0.95 | 0.37 |
| mid | -68% | -0.68% | -0.50 | 0.33 |
| high | -92% | -0.92% | -0.62 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.091% | -9.2% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.044% | 4.5% | 2517 |
| CNAC@2017-08-10 | DMTK | -0.044% | -4.4% | 213 |
| Z@2011-07-20 | Z | -0.043% | -4.3% | 2391 |
| SZI@2004-05-12 | XPO | -0.042% | -4.2% | 2370 |
| PTC@2004-01-02 | PAR | -0.041% | -4.1% | 442 |
| ESPR@2013-06-26 | ESPR | 0.040% | 4.0% | 1762 |
| AVII@2004-01-02 | SRPT | -0.039% | -4.0% | 2328 |
| SPWRA@2008-09-30 | SPWR | -0.039% | -3.9% | 2331 |
| SHOP@2015-05-21 | SHOP | -0.038% | -3.9% | 1310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00170 | 171.6% | -0.2926% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00098 | 295.4% | 0.2903% | 2.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00198 | 110.5% | -0.2185% | -2.2% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00388 | 45.1% | 0.1747% | 1.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00181 | -75.9% | 0.1371% | 1.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00133 | 95.1% | -0.1266% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1227% | -1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00147 | 83.0% | 0.1223% | 1.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00163 | 72.5% | -0.1185% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00069 | 168.1% | -0.1161% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -70% of the gross P&L (11% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.44% against 0.34%).
- Against the market: long side 0.45% a year (Sharpe 0.50), short side -0.13% (Sharpe -0.16; positive = its names lagged the market); long share 141%. Raw: long 8.32%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 443% | 1.51% | 0.89 | 0.33 |
| mid | -142% | -0.48% | -0.50 | 0.33 |
| high | -201% | -0.68% | -0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.051% | -14.9% | 2517 |
| CD@2004-01-02 | CAR | -0.034% | -9.8% | 2517 |
| BRKS@2004-01-02 | AZTA | 0.032% | 9.5% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.032% | 9.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.031% | -9.0% | 2331 |
| AVII@2004-01-02 | SRPT | -0.030% | -8.7% | 2328 |
| NSIT@2004-01-02 | NSIT | 0.029% | 8.5% | 2517 |
| IPGP@2006-12-13 | IPGP | -0.029% | -8.4% | 2517 |
| MTSI@2012-03-15 | MTSI | 0.028% | 8.2% | 1723 |
| ITCI@2014-01-31 | ITCI | -0.028% | -8.2% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1966% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1710% | -5.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00154 | 85.2% | 0.1313% | 3.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00158 | -82.8% | -0.1307% | -3.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1188% | 3.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00111 | 101.1% | 0.1122% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1121% | -3.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00105 | 106.0% | 0.1114% | 3.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1054% | -3.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00143 | -72.3% | -0.1034% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.17 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **71,787**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
