# r2_fl78_lockup_predrift__fo90

FL78 follow-on lock-up (adapted to members): -1 on the 10 sessions before X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.47 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.40 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 46% / -51% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 12.4% |
| cost-model cost a year | 6.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 2.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.27 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.04 | 0.03 |
| residual Sharpe after momentum and reversal | 0.47 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.36 |
| rank IC x 100 | -0.52 | -0.35 |
| IC t-stat | -2.46 | -2.01 |
| P&L t-stat, gross, unsmoothed | -0.14 | 0.11 |
| Sharpe, gross, best-net half-life | 0.33 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.01 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.33 | **0.47** | -0.33 | -0.01 | 0.09 |
| unsmoothed (h0) | -0.04 | -0.04 | -0.27 | 0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.18 | 0.07 | -0.04 | -0.13 | -0.30 | 0.02 | -0.13 | -0.00 | 0.12 | 0.16 | 0.22 | 0.14 | -0.09 | 0.14 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.04 | -4.20% | 3.65% | 28.9% |
| 2 | -0.17 | 0.25 | -1.00% | 2.25% | 17.8% |
| 5 | -0.04 | 0.33 | -0.18% | 1.56% | 12.4% |
| 10 | -0.09 | 0.23 | -0.38% | 1.10% | 8.8% |
| 20 | -0.17 | 0.10 | -0.65% | 0.78% | 6.2% |
| 40 | -0.15 | 0.08 | -0.54% | 0.59% | 4.7% |
| 60 | -0.11 | 0.11 | -0.39% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.60 | -0.55 | -0.55 | -0.50 | -0.44 | -0.49 | -0.53 | -0.52 | -0.53 | -0.58 | -0.62 | -0.68 | -0.59 | -0.46 | -0.41 | -0.45 | -0.45 | -0.49 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.72 | -0.13 | -0.51 | 0.20 | -0.28 | -0.13 | -0.51 |
| 2013 | -0.48 | 0.54 | 0.13 | 0.58 | -0.14 | 0.54 | 0.13 |
| 2014 | -1.15 | 0.29 | -0.15 | 0.43 | -0.28 | 0.29 | -0.15 |
| 2015 | -0.40 | 0.32 | -0.07 | 0.94 | 0.27 | 0.32 | -0.07 |
| 2016 | 0.08 | 0.09 | -0.33 | -0.98 | -1.66 | 0.09 | -0.33 |
| 2017 | -0.89 | 0.39 | -0.04 | -0.30 | -1.02 | 0.39 | -0.04 |
| 2018 | 0.18 | 1.27 | 0.90 | 0.93 | 0.42 | 1.27 | 0.90 |
| 2019 | 0.94 | -0.46 | -0.80 | -0.86 | -1.34 | -0.46 | -0.80 |
| 2020 | -0.27 | -0.11 | -0.37 | -1.17 | -1.57 | -0.11 | -0.37 |
| 2021 | -2.47 | 1.32 | 0.99 | 0.37 | -0.20 | 1.32 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.33

- Top 1% of name-days: -140% of the gross P&L (46% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.89% against 1.63%).
- Against the market: long side -0.52% a year (Sharpe -0.20), short side 2.13% (Sharpe 0.35; positive = its names lagged the market); long share -32%. Raw: long 7.35%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 2.17% | 0.77 | 0.27 |
| mid | 5% | 0.08% | 0.02 | 0.37 |
| high | -38% | -0.62% | -0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EPZM@2013-05-31 | EPZM | -0.274% | -16.8% | 1784 |
| RARX@2016-10-26 |  | -0.267% | -16.4% | 274 |
| AMRS@2010-09-28 | AMRS | 0.200% | 12.3% | 296 |
| RVNC@2014-02-06 | RVNC | 0.196% | 12.0% | 1510 |
| OMER@2009-10-08 | OMER | -0.176% | -10.8% | 1742 |
| AVII@2004-01-02 | SRPT | 0.175% | 10.8% | 2328 |
| ACAD@2004-05-27 | ACAD | -0.173% | -10.6% | 2245 |
| AVXS@2016-02-11 |  | -0.172% | -10.6% | 335 |
| CDE@2004-01-02 | CDE | -0.169% | -10.4% | 1968 |
| CODX@2017-07-12 | CODX | -0.166% | -10.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.02625 | 101.1% | -2.6536% | -16.3% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.05257 | 34.5% | -1.8116% | -11.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.02044 | 81.6% | -1.6671% | -10.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.01864 | 86.9% | -1.6192% | -10.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01447 | 95.9% | -1.3881% | -8.5% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.03170 | -39.7% | 1.2575% | 7.7% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.01991 | 55.4% | -1.1025% | -6.8% |  |
| 2020-03-24 | TGTX@2013-05-30 | TGTX | -0.04208 | 26.2% | -1.1014% | -6.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02613 | -41.2% | 1.0766% | 6.6% |  |
| 2012-08-20 | ROSG@2007-02-27 | ROSG | -0.04553 | 23.4% | -1.0638% | -6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1393% of the gross P&L (53% of the absolute contributions); top 10 names: 270%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.55% against -0.31%).
- Against the market: long side -0.68% a year (Sharpe -0.22), short side 0.35% (Sharpe 0.05; positive = its names lagged the market); long share 210%. Raw: long 7.17%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -628% | 1.94% | 0.46 | 0.27 |
| mid | 419% | -1.29% | -0.26 | 0.37 |
| high | 309% | -0.96% | -0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MCP@2010-07-29 | MCP | 0.546% | -176.4% | 518 |
| RARX@2016-10-26 |  | -0.530% | 171.5% | 274 |
| HNR@2004-01-02 | HNR | -0.488% | 157.9% | 305 |
| XON@2013-08-08 |  | -0.418% | 135.2% | 1331 |
| AXSM@2015-11-19 | AXSM | 0.398% | -128.7% | 695 |
| BHVN@2017-05-04 | BHVN | -0.342% | 110.7% | 920 |
| D@2004-01-02 | D | 0.327% | -105.7% | 2499 |
| OMER@2009-10-08 | OMER | -0.323% | 104.4% | 1730 |
| CODX@2017-07-12 | CODX | -0.312% | 101.0% | 442 |
| AMRS@2010-09-28 | AMRS | 0.309% | -99.8% | 290 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.06715 | 86.9% | -5.8344% | 188.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.05365 | 101.1% | -5.4240% | 175.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.03447 | 81.6% | -2.8116% | 91.0% |  |
| 2018-09-24 | XON@2013-08-08 | XON | -0.08267 | 31.5% | -2.6057% | 84.3% |  |
| 2017-03-21 | CLVS@2011-11-16 | CLVS | -0.29089 | -7.8% | 2.2631% | -73.3% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.06519 | 34.5% | -2.2465% | 72.7% |  |
| 2019-05-07 | SEDG@2015-03-26 | SEDG | -0.09454 | 22.7% | -2.1459% | 69.5% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.04731 | -42.1% | 1.9938% | -64.5% |  |
| 2020-03-27 | CLVS@2011-11-16 | CLVS | -0.05317 | 32.0% | -1.7035% | 55.1% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | -0.05628 | -29.9% | 1.6817% | -54.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.66 | -0.49 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **68,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
