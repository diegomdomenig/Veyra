# r2_pa3_voltime_resid_s__etf_s

OU s-score (60 sessions, half-life <= 30) of PA1's out-of-sample ETF residual in trading time: PA1 __oos with the volume clock.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.42 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 6% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.69 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.68 | 0.58 |
| residual Sharpe after momentum and reversal | 0.42 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.75 |
| rank IC x 100 | -0.01 | 0.00 |
| IC t-stat | -0.06 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.62 |
| Sharpe, gross, best-net half-life | 0.53 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.80 | **0.42** | 0.05 | 0.21 | 0.28 |
| unsmoothed (h0) | 0.68 | 0.15 | 0.07 | 0.31 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.16 | 0.04 | -0.06 | 0.05 | 0.05 | 0.28 | -0.24 | 0.15 | 0.00 | -0.10 | -0.02 | -0.04 | -0.03 | 0.06 | 0.17 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.68 | -3.58% | 4.54% | 36.0% |
| 2 | -0.57 | 0.75 | -0.97% | 2.00% | 15.9% |
| 5 | -0.25 | 0.80 | -0.39% | 1.37% | 10.8% |
| 10 | -0.22 | 0.67 | -0.32% | 1.05% | 8.3% |
| 20 | -0.21 | 0.55 | -0.30% | 0.83% | 6.6% |
| 40 | -0.16 | 0.52 | -0.22% | 0.69% | 5.5% |
| 60 | -0.11 | 0.53 | -0.15% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.06 | 0.07 | 0.06 | 0.07 | 0.11 | 0.09 | 0.08 | 0.08 | 0.08 | 0.09 | 0.06 | 0.05 | 0.05 | 0.06 | 0.07 | 0.04 | 0.02 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.51 | -1.41 | -3.01 | -2.02 | -6.33 | 1.23 | 0.42 |
| 2013 | -0.13 | 0.46 | -1.28 | -0.09 | -5.01 | 0.26 | -0.63 |
| 2014 | 0.18 | 1.70 | 0.26 | 1.26 | -2.61 | 0.20 | -0.50 |
| 2015 | 0.11 | 0.53 | -0.88 | 1.00 | -2.94 | -0.06 | -0.80 |
| 2016 | -0.15 | 1.22 | 0.01 | 0.04 | -3.36 | -0.28 | -0.97 |
| 2017 | 0.17 | 1.10 | -0.51 | 0.97 | -3.52 | 2.01 | 1.27 |
| 2018 | 0.21 | 1.17 | -0.26 | 2.56 | -1.34 | -0.04 | -0.74 |
| 2019 | -0.47 | -0.16 | -1.48 | -1.45 | -4.72 | 0.23 | -0.45 |
| 2020 | 0.29 | 0.93 | 0.41 | 1.50 | 0.18 | -0.09 | -0.54 |
| 2021 | 0.24 | 2.19 | 1.27 | 1.64 | -0.53 | 2.03 | 1.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.80

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.32% against 1.23%).
- Against the market: long side 0.47% a year (Sharpe 0.61), short side 0.77% (Sharpe 0.77; positive = its names lagged the market); long share 38%. Raw: long 8.31%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.35% | 0.44 | 0.33 |
| mid | 38% | 0.47% | 0.60 | 0.33 |
| high | 33% | 0.40% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.038% | 3.1% | 1773 |
| SGMS@2004-01-02 | SGMS | 0.035% | 2.9% | 2342 |
| AVM@2004-01-02 |  | 0.030% | 2.4% | 2167 |
| IMGN@2004-01-02 | IMGN | 0.029% | 2.4% | 1399 |
| IMPV@2011-11-09 | IMPV | -0.028% | -2.3% | 1324 |
| KMRT@2004-01-02 | SHLD | -0.027% | -2.2% | 1337 |
| TK@2004-01-02 | TK | -0.027% | -2.2% | 1575 |
| RH@2012-11-02 | RH | -0.026% | -2.1% | 1799 |
| GDOT@2010-07-22 | GDOT | 0.023% | 1.9% | 2355 |
| GLNG@2004-01-02 | GLNG | 0.023% | 1.9% | 2421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1566% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1315% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1169% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1169% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00120 | 95.1% | -0.1142% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1139% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1058% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00104 | 101.1% | -0.1056% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00066 | 151.2% | -0.1001% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00058 | 170.8% | 0.0997% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 73% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.33% against 1.21%).
- Against the market: long side 0.37% a year (Sharpe 0.43), short side 0.84% (Sharpe 0.62; positive = its names lagged the market); long share 31%. Raw: long 8.22%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.48% | 0.53 | 0.33 |
| mid | 39% | 0.47% | 0.51 | 0.33 |
| high | 21% | 0.25% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.038% | -3.2% | 1846 |
| CONN@2004-01-02 | CONN | 0.033% | 2.8% | 1609 |
| AVM@2004-01-02 |  | 0.031% | 2.5% | 2035 |
| GDOT@2010-07-22 | GDOT | 0.028% | 2.4% | 2186 |
| BZH@2004-01-02 | BZH | 0.027% | 2.3% | 1712 |
| STRP@2013-08-01 |  | -0.027% | -2.3% | 397 |
| THC@2004-01-02 | THC | 0.027% | 2.2% | 2039 |
| RXN@2012-03-29 |  | 0.025% | 2.1% | 1658 |
| TSRO@2012-06-28 | TSRO | 0.025% | 2.1% | 1202 |
| JWN@2004-01-02 | JWN | -0.025% | -2.1% | 2124 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00070 | 295.4% | -0.2065% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 130.4% | 0.1604% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1460% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1338% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00103 | 120.1% | -0.1236% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1221% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00112 | 108.0% | -0.1208% | -1.0% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00202 | 57.4% | 0.1162% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1134% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1120% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.10 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **2,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
