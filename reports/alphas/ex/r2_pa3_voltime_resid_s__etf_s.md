# r2_pa3_voltime_resid_s__etf_s

OU s-score (60 sessions, half-life <= 30) of PA1's out-of-sample ETF residual in trading time: PA1 __oos with the volume clock.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.42 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 11% / 6% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.67 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.69 | 0.57 |
| residual Sharpe after momentum and reversal | 0.42 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.73 |
| rank IC x 100 | -0.01 | -0.00 |
| IC t-stat | -0.08 | -0.05 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.60 |
| Sharpe, gross, best-net half-life | 0.48 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.42** | 0.06 | 0.21 | 0.29 |
| unsmoothed (h0) | 0.69 | 0.12 | 0.08 | 0.32 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | 0.06 | -0.05 | 0.05 | 0.08 | 0.30 | -0.26 | 0.16 | -0.02 | -0.12 | -0.02 | -0.03 | -0.00 | 0.09 | 0.20 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.69 | -3.57% | 4.54% | 36.0% |
| 2 | -0.55 | 0.77 | -0.94% | 2.00% | 15.9% |
| 5 | -0.24 | 0.82 | -0.36% | 1.37% | 10.8% |
| 10 | -0.21 | 0.68 | -0.30% | 1.05% | 8.3% |
| 20 | -0.23 | 0.53 | -0.33% | 0.83% | 6.6% |
| 40 | -0.20 | 0.49 | -0.27% | 0.69% | 5.5% |
| 60 | -0.15 | 0.48 | -0.21% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.05 | 0.06 | 0.06 | 0.07 | 0.10 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.06 | 0.05 | 0.05 | 0.06 | 0.07 | 0.05 | 0.03 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.45 | -1.12 | -2.73 | -1.91 | -6.25 | 1.22 | 0.39 |
| 2013 | -0.17 | 0.35 | -1.44 | -0.25 | -5.24 | 0.18 | -0.71 |
| 2014 | 0.20 | 1.54 | 0.13 | 1.33 | -2.45 | 0.22 | -0.48 |
| 2015 | 0.11 | 0.81 | -0.65 | 1.03 | -3.00 | -0.10 | -0.86 |
| 2016 | -0.19 | 1.24 | 0.04 | 0.01 | -3.36 | -0.29 | -0.97 |
| 2017 | 0.17 | 1.01 | -0.61 | 1.20 | -3.32 | 1.64 | 0.90 |
| 2018 | 0.24 | 1.09 | -0.34 | 2.60 | -1.27 | 0.31 | -0.38 |
| 2019 | -0.47 | -0.11 | -1.42 | -1.45 | -4.70 | 0.34 | -0.36 |
| 2020 | 0.28 | 0.92 | 0.39 | 1.44 | 0.13 | -0.32 | -0.74 |
| 2021 | 0.23 | 2.20 | 1.29 | 1.63 | -0.56 | 1.96 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 42% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.35% against 1.25%).
- Against the market: long side 0.49% a year (Sharpe 0.65), short side 0.77% (Sharpe 0.77; positive = its names lagged the market); long share 39%. Raw: long 8.37%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.32% | 0.40 | 0.33 |
| mid | 35% | 0.44% | 0.55 | 0.33 |
| high | 40% | 0.50% | 0.61 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.037% | 3.0% | 1774 |
| SGMS@2004-01-02 | SGMS | 0.035% | 2.8% | 2341 |
| AVM@2004-01-02 |  | 0.030% | 2.4% | 2167 |
| IMGN@2004-01-02 | IMGN | 0.029% | 2.3% | 1399 |
| IMPV@2011-11-09 | IMPV | -0.028% | -2.2% | 1324 |
| TK@2004-01-02 | TK | -0.027% | -2.1% | 1575 |
| RH@2012-11-02 | RH | -0.026% | -2.1% | 1798 |
| GLNG@2004-01-02 | GLNG | 0.026% | 2.0% | 2423 |
| KMRT@2004-01-02 | SHLD | -0.024% | -1.9% | 1344 |
| TSRO@2012-06-28 | TSRO | 0.023% | 1.9% | 1289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1550% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1333% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1166% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00050 | 230.9% | -0.1166% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1143% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00101 | 112.2% | -0.1131% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00095 | 112.4% | -0.1069% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00102 | 101.1% | -0.1031% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0986% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 130.4% | 0.0935% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.34% against 1.22%).
- Against the market: long side 0.42% a year (Sharpe 0.49), short side 0.81% (Sharpe 0.59; positive = its names lagged the market); long share 34%. Raw: long 8.30%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.46% | 0.51 | 0.33 |
| mid | 37% | 0.45% | 0.49 | 0.33 |
| high | 25% | 0.31% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.038% | -3.1% | 1844 |
| CONN@2004-01-02 | CONN | 0.032% | 2.7% | 1609 |
| AVM@2004-01-02 |  | 0.031% | 2.5% | 2035 |
| GDOT@2010-07-22 | GDOT | 0.028% | 2.3% | 2184 |
| BZH@2004-01-02 | BZH | 0.027% | 2.2% | 1708 |
| STRP@2013-08-01 |  | -0.026% | -2.2% | 397 |
| TSRO@2012-06-28 | TSRO | 0.025% | 2.0% | 1199 |
| RXN@2012-03-29 |  | 0.025% | 2.0% | 1658 |
| THC@2004-01-02 | THC | 0.025% | 2.0% | 2040 |
| JWN@2004-01-02 | JWN | -0.025% | -2.0% | 2123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00069 | 295.4% | -0.2050% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 130.4% | 0.1598% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1512% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1476% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00117 | 112.2% | -0.1318% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00103 | 120.1% | -0.1239% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1236% | -1.0% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00211 | 57.4% | 0.1209% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1194% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00088 | 130.0% | -0.1143% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.10 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **9,956**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
