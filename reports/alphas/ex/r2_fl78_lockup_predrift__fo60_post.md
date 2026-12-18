# r2_fl78_lockup_predrift__fo60_post

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 9 sessions after it, X' = the offering's known date + 60 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.01 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.04 / -0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 589% / 41% / 144% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.73 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0068 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.14 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.60 | -0.57 |
| residual Sharpe after momentum and reversal | -0.01 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.01 |
| rank IC x 100 | -0.59 | -0.43 |
| IC t-stat | -2.73 | -2.38 |
| P&L t-stat, gross, unsmoothed | -1.90 | -1.75 |
| Sharpe, gross, best-net half-life | -0.16 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.15 | **-0.01** | -0.30 | -0.03 | 0.10 |
| unsmoothed (h0) | -0.60 | -0.55 | -0.18 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.28 | 0.06 | -0.01 | -0.20 | -0.41 | 0.09 | -0.22 | 0.03 | 0.19 | 0.22 | 0.33 | 0.23 | -0.14 | 0.28 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.60 | -7.41% | 3.29% | 26.1% |
| 2 | -1.03 | -0.59 | -5.79% | 2.22% | 17.6% |
| 5 | -0.65 | -0.29 | -3.23% | 1.54% | 12.3% |
| 10 | -0.45 | -0.15 | -2.00% | 1.10% | 8.7% |
| 20 | -0.41 | -0.15 | -1.65% | 0.77% | 6.1% |
| 40 | -0.38 | -0.16 | -1.47% | 0.59% | 4.7% |
| 60 | -0.37 | -0.16 | -1.39% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.41 | -0.45 | -0.39 | -0.46 | -0.45 | -0.50 | -0.57 | -0.57 | -0.62 | -0.53 | -0.55 | -0.54 | -0.46 | -0.42 | -0.43 | -0.44 | -0.57 | -0.52 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | 2.16 | 1.85 | 2.35 | 1.77 | 1.65 | 1.44 |
| 2013 | 0.13 | -1.01 | -1.43 | -2.11 | -2.86 | -0.24 | -0.54 |
| 2014 | -0.73 | 0.48 | 0.09 | -1.87 | -2.60 | -0.13 | -0.38 |
| 2015 | -0.50 | 0.01 | -0.30 | -1.68 | -2.24 | -0.67 | -0.88 |
| 2016 | 0.31 | 0.53 | 0.19 | 0.00 | -0.67 | 1.57 | 1.32 |
| 2017 | -0.84 | -0.26 | -0.60 | 0.18 | -0.26 | -0.28 | -0.53 |
| 2018 | -0.16 | 1.17 | 0.87 | 0.59 | -0.01 | 0.79 | 0.59 |
| 2019 | -0.74 | -1.27 | -1.57 | -1.40 | -2.06 | -1.15 | -1.38 |
| 2020 | -0.79 | -1.63 | -1.85 | -1.98 | -2.42 | -1.80 | -1.95 |
| 2021 | -1.73 | -0.95 | -1.22 | -0.63 | -1.03 | -0.24 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.15

- Top 1% of name-days: 589% of the gross P&L (41% of the absolute contributions); top 10 names: 144%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.17% against -0.66%).
- Against the market: long side -0.71% a year (Sharpe -0.29), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 108%. Raw: long 7.16%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -210% | 1.39% | 0.58 | 0.27 |
| mid | -4% | 0.02% | 0.01 | 0.37 |
| high | 314% | -2.07% | -0.83 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODX@2017-07-12 | CODX | -0.349% | 52.9% | 442 |
| RVNC@2014-02-06 | RVNC | 0.301% | -45.7% | 1510 |
| NVAX@2004-01-02 | NVAX | -0.273% | 41.5% | 985 |
| GEB@2004-01-02 | INO | -0.230% | 34.9% | 1305 |
| FTSV@2018-06-28 |  | -0.203% | 30.9% | 62 |
| RARX@2016-10-26 |  | -0.194% | 29.5% | 274 |
| THLD@2005-02-04 | MTEM | 0.185% | -28.1% | 462 |
| GME@2004-01-02 | GME | -0.175% | 26.6% | 2285 |
| BHVN@2017-05-04 | BHVN | -0.173% | 26.3% | 925 |
| MXWL@2004-01-02 | MXWL | 0.166% | -25.2% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.02102 | 101.1% | -2.1247% | 32.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.02213 | 86.9% | -1.9224% | 29.2% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | -0.03265 | 43.7% | -1.4263% | 21.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.02261 | 61.9% | -1.3984% | 21.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.02095 | 61.9% | -1.2971% | 19.7% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.02592 | 41.0% | -1.0621% | 16.2% |  |
| 2020-04-06 | CODX@2017-07-12 | CODX | -0.03845 | 25.7% | -0.9895% | 15.0% |  |
| 2012-04-03 | THLD@2005-02-04 | THLD | -0.08006 | -11.8% | 0.9464% | -14.4% |  |
| 2015-01-08 | RGLS@2012-10-04 | RGLS | -0.06267 | 15.0% | -0.9393% | 14.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.01271 | 72.7% | -0.9236% | 14.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.60

- Top 1% of name-days: 167% of the gross P&L (53% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe -0.61 (return a year -3.66% against -3.86%).
- Against the market: long side -1.13% a year (Sharpe -0.36), short side -2.72% (Sharpe -0.37; positive = its names lagged the market); long share 29%. Raw: long 6.63%, short -10.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.88% | -0.25 | 0.27 |
| mid | 18% | -0.69% | -0.15 | 0.37 |
| high | 60% | -2.30% | -0.56 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRIN@2013-03-22 | MRIN | -0.524% | 13.6% | 84 |
| RXDX@2014-03-14 |  | -0.410% | 10.6% | 78 |
| ROSG@2007-02-27 | ROSG | 0.373% | -9.6% | 63 |
| TTPH@2013-03-20 | TTPH | -0.352% | 9.1% | 332 |
| NVAX@2004-01-02 | NVAX | -0.344% | 8.9% | 985 |
| FIVE@2012-07-19 | FIVE | -0.328% | 8.5% | 2108 |
| PRTA@2012-12-21 | PRTA | -0.317% | 8.2% | 1899 |
| CRZO@2004-01-02 |  | 0.299% | -7.7% | 1993 |
| OAS@2010-06-17 | OAS | -0.299% | 7.7% | 1887 |
| GEB@2004-01-02 | INO | -0.290% | 7.5% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.07652 | 61.9% | -4.7339% | 12.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.05678 | 72.7% | -4.1258% | 10.7% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | -0.07139 | -33.8% | 2.4102% | -6.2% |  |
| 2018-11-07 | INFN@2007-06-07 | INFN | -0.07059 | -33.4% | 2.3569% | -6.1% |  |
| 2021-11-04 | PENN@2004-01-02 | PENN | -0.11086 | -21.1% | 2.3367% | -6.1% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.04949 | 45.9% | -2.2717% | 5.9% |  |
| 2012-12-13 | RIGL@2004-01-02 | RIGL | -0.06490 | -34.6% | 2.2481% | -5.8% |  |
| 2013-09-10 | FIVE@2012-07-19 | FIVE | -0.12973 | 17.2% | -2.2285% | 5.8% |  |
| 2012-10-01 | SNTA@2007-02-06 | SNTA | -0.09389 | 23.5% | -2.2057% | 5.7% |  |
| 2021-11-09 | AMRS@2010-09-28 | AMRS | -0.05005 | -38.7% | 1.9358% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.65 | -0.61 | -0.76 |

## Trials

Trials in this window, every evaluation counted: **69,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
