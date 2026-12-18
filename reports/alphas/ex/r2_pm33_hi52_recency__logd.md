# r2_pm33_hi52_recency__logd

-ln(1 + days since the 252-session closing high), as of t-6, z-scored.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 13% / 24% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.06 |
| residual Sharpe after momentum and reversal | 0.20 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.27 |
| rank IC x 100 | 0.56 | 0.83 |
| IC t-stat | 3.88 | 4.17 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.20 |
| Sharpe, gross, best-net half-life | 0.42 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.88 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.20** | 0.79 | -0.00 | 0.92 |
| unsmoothed (h0) | 0.24 | -0.16 | 0.64 | -0.05 | 0.84 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | 0.15 | 0.02 | -0.04 | -0.03 | 0.90 | -0.02 | 0.40 | 0.21 | -0.36 | -0.36 | -0.27 | -0.27 | 0.28 | 0.88 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.24 | -1.13% | 1.63% | 13.0% |
| 2 | -0.07 | 0.27 | -0.22% | 0.84% | 6.7% |
| 5 | 0.07 | 0.33 | 0.23% | 0.61% | 4.9% |
| 10 | 0.16 | 0.39 | 0.55% | 0.49% | 3.9% |
| 20 | 0.21 | 0.40 | 0.75% | 0.41% | 3.2% |
| 40 | 0.23 | 0.40 | 0.86% | 0.35% | 2.8% |
| 60 | 0.26 | 0.42 | 0.98% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.57 | 0.55 | 0.55 | 0.55 | 0.56 | 0.56 | 0.58 | 0.59 | 0.58 | 0.58 | 0.59 | 0.60 | 0.59 | 0.58 | 0.58 | 0.58 | 0.57 | 0.57 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.62 | 0.40 | -0.01 | -0.76 | 0.62 | 0.40 |
| 2013 | 0.59 | 0.38 | 0.14 | 0.68 | -0.53 | 0.38 | 0.14 |
| 2014 | 0.35 | -0.14 | -0.39 | 0.36 | -0.74 | -0.14 | -0.39 |
| 2015 | 1.48 | 1.57 | 1.42 | 1.49 | 0.95 | 1.57 | 1.42 |
| 2016 | -0.09 | -1.26 | -1.44 | -1.03 | -1.73 | -1.26 | -1.44 |
| 2017 | 0.53 | 1.13 | 0.94 | 0.15 | -0.70 | 1.13 | 0.94 |
| 2018 | 0.88 | 0.75 | 0.58 | 1.07 | 0.45 | 0.75 | 0.58 |
| 2019 | 0.17 | -0.21 | -0.35 | -0.42 | -0.93 | -0.21 | -0.35 |
| 2020 | 0.60 | 0.41 | 0.30 | -0.05 | -0.34 | 0.41 | 0.30 |
| 2021 | 0.89 | 0.91 | 0.76 | 0.60 | -0.10 | 0.91 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -56% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.52% against 1.56%).
- Against the market: long side 1.11% a year (Sharpe 0.44), short side 0.46% (Sharpe 0.32; positive = its names lagged the market); long share 71%. Raw: long 8.97%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.21% | 0.20 | 0.32 |
| mid | 61% | 0.95% | 0.59 | 0.34 |
| high | 25% | 0.39% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.057% | 3.6% | 695 |
| IMMU@2004-01-02 |  | 0.044% | 2.8% | 926 |
| TWST@2018-10-31 | TWST | 0.037% | 2.4% | 464 |
| ENPH@2012-03-30 | ENPH | 0.037% | 2.4% | 989 |
| CCw@2015-06-19 | CC | 0.035% | 2.2% | 1385 |
| AEGR@2010-10-22 | AEGR | 0.034% | 2.2% | 817 |
| NVAX@2004-01-02 | NVAX | 0.034% | 2.2% | 985 |
| FATE@2013-10-01 | FATE | 0.033% | 2.1% | 775 |
| NVDA@2004-01-02 | NVDA | 0.033% | 2.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.032% | 2.0% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00173 | 199.7% | 0.3454% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00167 | 140.1% | 0.2337% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00169 | 98.0% | 0.1660% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00231 | 70.5% | 0.1630% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1297% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1233% | -0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00147 | -81.2% | -0.1193% | -0.8% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00139 | 83.4% | 0.1159% | 0.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00123 | -91.8% | -0.1127% | -0.7% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00109 | 101.1% | 0.1099% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -37% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.73% against 0.75%).
- Against the market: long side 0.52% a year (Sharpe 0.20), short side 0.25% (Sharpe 0.20; positive = its names lagged the market); long share 68%. Raw: long 8.38%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.15% | 0.15 | 0.31 |
| mid | 52% | 0.39% | 0.29 | 0.34 |
| high | 29% | 0.22% | 0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.038% | 5.1% | 695 |
| OSTK@2004-01-02 | OSTK | 0.032% | 4.3% | 2181 |
| IMMU@2004-01-02 |  | 0.032% | 4.3% | 926 |
| TWST@2018-10-31 | TWST | 0.032% | 4.2% | 464 |
| BLUE@2013-06-19 | BLUE | 0.027% | 3.6% | 1868 |
| VSTO@2015-02-10 | VSTO | 0.026% | 3.5% | 1491 |
| CSIQ@2006-11-09 | CSIQ | 0.026% | 3.5% | 2142 |
| TCK@2006-06-29 | TECK | 0.025% | 3.3% | 2434 |
| PCYC@2004-01-02 |  | 0.025% | 3.3% | 857 |
| NTLA@2016-05-06 | NTLA | 0.025% | 3.3% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00111 | 199.7% | 0.2224% | 3.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00235 | -82.8% | -0.1946% | -2.6% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00121 | 140.1% | 0.1693% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1480% | 2.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00180 | -75.9% | -0.1368% | -1.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00190 | 70.5% | 0.1339% | 1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00134 | 98.0% | 0.1315% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1257% | -1.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00166 | 74.1% | 0.1232% | 1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00130 | 85.3% | 0.1108% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.52 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **28,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
