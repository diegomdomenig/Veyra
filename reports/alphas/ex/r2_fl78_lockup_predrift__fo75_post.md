# r2_fl78_lockup_predrift__fo75_post

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 9 sessions after it, X' = the offering's known date + 75 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -135% / 46% / -43% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.54 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 12.3% |
| cost-model cost a year | 6.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.56% / 2.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.29 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.04 | 0.10 |
| residual Sharpe after momentum and reversal | 0.48 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.37 |
| rank IC x 100 | -0.53 | -0.35 |
| IC t-stat | -2.54 | -2.03 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.31 |
| Sharpe, gross, best-net half-life | 0.34 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.01 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.34 | **0.48** | -0.33 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.04 | 0.04 | -0.27 | 0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.18 | 0.06 | -0.04 | -0.13 | -0.30 | 0.02 | -0.13 | -0.01 | 0.12 | 0.15 | 0.23 | 0.13 | -0.09 | 0.14 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.04 | -3.37% | 3.38% | 26.9% |
| 2 | -0.14 | 0.27 | -0.86% | 2.24% | 17.7% |
| 5 | -0.02 | 0.34 | -0.11% | 1.55% | 12.3% |
| 10 | -0.08 | 0.23 | -0.36% | 1.10% | 8.8% |
| 20 | -0.16 | 0.10 | -0.62% | 0.78% | 6.2% |
| 40 | -0.13 | 0.10 | -0.47% | 0.59% | 4.7% |
| 60 | -0.09 | 0.13 | -0.31% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.60 | -0.50 | -0.48 | -0.53 | -0.43 | -0.42 | -0.57 | -0.54 | -0.61 | -0.52 | -0.59 | -0.77 | -0.63 | -0.50 | -0.43 | -0.49 | -0.46 | -0.46 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | 0.28 | -0.09 | 0.75 | 0.30 | 0.28 | -0.09 |
| 2013 | -0.55 | 0.42 | -0.00 | 0.39 | -0.28 | 0.42 | -0.00 |
| 2014 | -1.36 | 0.19 | -0.25 | 0.70 | 0.03 | 0.19 | -0.25 |
| 2015 | -0.20 | 0.24 | -0.15 | 1.00 | 0.39 | 0.24 | -0.15 |
| 2016 | -0.24 | 0.08 | -0.34 | -0.89 | -1.59 | 0.08 | -0.34 |
| 2017 | -0.75 | 0.22 | -0.21 | -0.66 | -1.31 | 0.22 | -0.21 |
| 2018 | 0.24 | 1.41 | 1.05 | 1.06 | 0.57 | 1.41 | 1.05 |
| 2019 | 0.67 | -0.47 | -0.81 | -0.90 | -1.35 | -0.47 | -0.81 |
| 2020 | -0.22 | -0.10 | -0.36 | -0.93 | -1.28 | -0.10 | -0.36 |
| 2021 | -2.42 | 1.28 | 0.96 | 0.27 | -0.24 | 1.28 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.34

- Top 1% of name-days: -135% of the gross P&L (46% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.94% against 1.69%).
- Against the market: long side -0.56% a year (Sharpe -0.22), short side 2.24% (Sharpe 0.37; positive = its names lagged the market); long share -34%. Raw: long 7.30%, short -5.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 2.17% | 0.77 | 0.27 |
| mid | 5% | 0.08% | 0.02 | 0.37 |
| high | -33% | -0.56% | -0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EPZM@2013-05-31 | EPZM | -0.271% | -16.0% | 1784 |
| RARX@2016-10-26 |  | -0.250% | -14.8% | 274 |
| AVII@2004-01-02 | SRPT | 0.245% | 14.5% | 2328 |
| AMRS@2010-09-28 | AMRS | 0.214% | 12.7% | 296 |
| RVNC@2014-02-06 | RVNC | 0.194% | 11.5% | 1510 |
| CDE@2004-01-02 | CDE | -0.183% | -10.8% | 1968 |
| OMER@2009-10-08 | OMER | -0.179% | -10.6% | 1742 |
| ACAD@2004-05-27 | ACAD | -0.176% | -10.4% | 2245 |
| AVXS@2016-02-11 |  | -0.165% | -9.8% | 335 |
| BHVN@2017-05-04 | BHVN | -0.159% | -9.4% | 925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.02462 | 101.1% | -2.4896% | -14.7% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.05508 | 34.5% | -1.8981% | -11.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.01884 | 86.9% | -1.6367% | -9.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01939 | 81.6% | -1.5820% | -9.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01332 | 95.9% | -1.2778% | -7.6% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.02186 | -54.9% | 1.1989% | 7.1% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.02965 | -39.7% | 1.1761% | 7.0% |  |
| 2020-03-24 | TGTX@2013-05-30 | TGTX | -0.04291 | 26.2% | -1.1231% | -6.6% |  |
| 2012-08-20 | ROSG@2007-02-27 | ROSG | -0.04789 | 23.4% | -1.1191% | -6.6% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.02015 | 55.4% | -1.1156% | -6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1376% of the gross P&L (53% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 1.10% against 0.26%).
- Against the market: long side -0.59% a year (Sharpe -0.20), short side 0.83% (Sharpe 0.10; positive = its names lagged the market); long share -248%. Raw: long 7.14%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 773% | 2.01% | 0.47 | 0.27 |
| mid | -390% | -1.01% | -0.21 | 0.37 |
| high | -283% | -0.73% | -0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 |  | -0.533% | -205.5% | 274 |
| HNR@2004-01-02 | HNR | -0.462% | -178.3% | 303 |
| XON@2013-08-08 |  | -0.371% | -143.0% | 1329 |
| MCP@2010-07-29 | MCP | 0.369% | 142.2% | 516 |
| AXSM@2015-11-19 | AXSM | 0.334% | 128.8% | 695 |
| D@2004-01-02 | D | 0.327% | 126.2% | 2495 |
| ENPH@2012-03-30 | ENPH | 0.322% | 124.1% | 984 |
| BHVN@2017-05-04 | BHVN | -0.321% | -123.7% | 920 |
| AVXS@2016-02-11 |  | -0.286% | -110.1% | 331 |
| AMRS@2010-09-28 | AMRS | 0.274% | 105.8% | 288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.06715 | 86.9% | -5.8344% | -225.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.05365 | 101.1% | -5.4240% | -209.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.03447 | 81.6% | -2.8116% | -108.5% |  |
| 2019-05-07 | SEDG@2015-03-26 | SEDG | -0.11626 | 22.7% | -2.6389% | -101.8% |  |
| 2018-09-24 | XON@2013-08-08 | XON | -0.08267 | 31.5% | -2.6057% | -100.6% |  |
| 2017-03-21 | CLVS@2011-11-16 | CLVS | -0.29089 | -7.8% | 2.2631% | 87.3% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.07295 | 30.9% | -2.2554% | -87.0% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.06519 | 34.5% | -2.2465% | -86.7% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.04894 | 41.0% | -2.0058% | -77.4% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.04731 | -42.1% | 1.9938% | 76.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | -0.49 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **69,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
