# dx_ftd_constraint

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 10-session mean [n=10, rank].

Family D, catalogue idea S7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 13% / -35% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.93 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.46** | -0.08 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.27 | 0.26 | -0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.02 | -0.40 | -0.08 | 0.21 | -0.68 | -0.16 | -0.06 | -0.07 | 0.12 | 0.14 | 0.21 | 0.31 | 0.16 | -0.25 | 0.63 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.27 | -1.42% | 1.57% | 12.5% |
| 2 | -0.72 | 0.27 | -1.10% | 1.26% | 10.0% |
| 5 | -0.47 | 0.29 | -0.77% | 0.99% | 7.8% |
| 10 | -0.25 | 0.32 | -0.45% | 0.77% | 6.1% |
| 20 | -0.06 | 0.36 | -0.12% | 0.58% | 4.6% |
| 40 | 0.06 | 0.39 | 0.12% | 0.45% | 3.5% |
| 60 | 0.09 | 0.39 | 0.20% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 | 0.11 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.12 | 0.13 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.27 | 0.91 | 1.90 | 0.59 | 1.27 | 0.91 |
| 2013 | 0.01 | -0.25 | -0.66 | 0.04 | -1.59 | -0.25 | -0.66 |
| 2014 | 0.34 | 1.96 | 1.58 | 2.64 | 1.14 | 1.96 | 1.58 |
| 2015 | 0.23 | 1.31 | 0.93 | 0.49 | -0.89 | 1.31 | 0.93 |
| 2016 | 0.63 | 2.93 | 2.61 | 2.33 | 1.06 | 2.93 | 2.61 |
| 2017 | 0.02 | 0.84 | 0.45 | 0.62 | -0.88 | 0.84 | 0.45 |
| 2018 | -0.11 | -0.41 | -0.79 | -0.29 | -1.83 | -0.41 | -0.79 |
| 2019 | 0.32 | 0.77 | 0.38 | 0.96 | -0.47 | 0.77 | 0.38 |
| 2020 | -0.66 | -2.27 | -2.47 | -2.62 | -3.45 | -2.27 | -2.47 |
| 2021 | 0.38 | 0.91 | 0.69 | -0.38 | -1.42 | 0.91 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -47% of the gross P&L (13% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.86% against 0.85%).
- Against the market: long side 0.70% a year (Sharpe 0.65), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 85%. Raw: long 8.58%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 296% | 2.52% | 0.88 | 0.36 |
| mid | -80% | -0.68% | -0.48 | 0.33 |
| high | -116% | -0.99% | -0.63 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.090% | -10.6% | 2517 |
| CNAC@2017-08-10 | DMTK | -0.048% | -5.6% | 213 |
| SZI@2004-05-12 | XPO | -0.040% | -4.7% | 2370 |
| SEDG@2015-03-26 | SEDG | -0.039% | -4.5% | 1449 |
| FTCH@2018-09-21 | FTCH | -0.038% | -4.5% | 428 |
| Z@2011-07-20 | Z | -0.037% | -4.4% | 2391 |
| AMD@2004-01-02 | AMD | -0.037% | -4.3% | 1532 |
| W@2014-10-02 | W | -0.036% | -4.2% | 1574 |
| PRTA@2012-12-21 | PRTA | 0.036% | 4.2% | 1911 |
| ESPR@2013-06-26 | ESPR | 0.035% | 4.2% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00110 | 295.4% | 0.3250% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00157 | 171.6% | -0.2691% | -3.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00183 | 110.5% | -0.2021% | -2.4% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00395 | 45.1% | 0.1778% | 2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00050 | 281.1% | 0.1419% | 1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00151 | 83.0% | 0.1254% | 1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00126 | 95.1% | -0.1194% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1142% | 1.3% |  |
| 2020-07-08 | NNVC@2013-09-25 | NNVC | 0.00432 | 25.9% | 0.1118% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1096% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -22% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.46% against 0.40%).
- Against the market: long side 0.43% a year (Sharpe 0.45), short side -0.05% (Sharpe -0.06; positive = its names lagged the market); long share 113%. Raw: long 8.25%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 355% | 1.43% | 0.79 | 0.33 |
| mid | -77% | -0.31% | -0.31 | 0.33 |
| high | -178% | -0.72% | -0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.050% | -12.5% | 2510 |
| SPWRA@2008-09-30 | SPWR | -0.029% | -7.2% | 2331 |
| AVII@2004-01-02 | SRPT | -0.026% | -6.5% | 2321 |
| CENX@2004-01-02 | CENX | 0.026% | 6.4% | 1965 |
| SPB@2010-03-18 | SPB | 0.025% | 6.3% | 2510 |
| KRA@2009-12-17 | KRA | 0.025% | 6.1% | 2510 |
| QSII@2004-01-02 | NXGN | 0.024% | 6.0% | 2510 |
| GIII@2004-01-02 | GIII | 0.024% | 5.9% | 2510 |
| IPGP@2006-12-13 | IPGP | -0.024% | -5.9% | 2510 |
| USNA@2004-01-02 | USNA | -0.022% | -5.4% | 2510 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1752% | 4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1686% | -4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1585% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00098 | 146.0% | 0.1429% | 3.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1292% | 3.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1045% | -2.6% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00224 | 45.1% | 0.1009% | 2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00102 | 98.0% | 0.1002% | 2.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00158 | -61.9% | -0.0979% | -2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00070 | 130.0% | -0.0905% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.15 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **71,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
