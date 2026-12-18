# r2_pa25_cluster_rel_rev__ou1530_c3

PA25 (a) with clusters cut to n / 3 and the 15:30 gap of day t.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.43 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.73 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.11% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.34 | 1.04 |
| residual Sharpe after momentum and reversal | 1.13 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.10 |
| rank IC x 100 | 0.30 | 0.26 |
| IC t-stat | 3.05 | 2.53 |
| P&L t-stat, gross, unsmoothed | 3.43 | 2.96 |
| Sharpe, gross, best-net half-life | 1.18 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.08 |
| best-net half-life | 5 | 10 |
| style R² | 0.50 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.34 | **1.13** | -0.01 | 0.40 | 0.51 |
| unsmoothed (h0) | 1.34 | 1.13 | -0.01 | 0.40 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.33 | 0.04 | -0.09 | 0.07 | 0.25 | -0.14 | -0.61 | 0.03 | -0.27 | 0.09 | 0.21 | 0.08 | 0.13 | 0.04 | 0.50 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 1.34 | -3.63% | 6.20% | 49.2% |
| 2 | -0.13 | 1.27 | -0.26% | 2.55% | 20.3% |
| 5 | 0.11 | 1.18 | 0.21% | 1.69% | 13.4% |
| 10 | 0.10 | 0.95 | 0.17% | 1.22% | 9.7% |
| 20 | -0.05 | 0.58 | -0.09% | 0.83% | 6.6% |
| 40 | -0.12 | 0.34 | -0.23% | 0.62% | 4.9% |
| 60 | -0.18 | 0.24 | -0.34% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.15 | 0.09 | 0.09 | 0.06 | 0.04 | 0.06 | 0.07 | 0.05 | 0.03 | 0.02 | 0.02 | -0.01 | -0.03 | -0.06 | -0.03 | -0.01 | -0.07 | -0.11 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.38 | -3.06 | 2.38 | -3.06 | 2.44 | 0.77 |
| 2013 | 0.28 | 1.10 | -5.07 | 1.10 | -5.07 | 0.34 | -1.53 |
| 2014 | 0.22 | 0.01 | -4.47 | 0.01 | -4.47 | 0.16 | -1.25 |
| 2015 | 0.48 | 1.53 | -2.93 | 1.53 | -2.93 | 0.47 | -0.93 |
| 2016 | 0.41 | 1.34 | -2.43 | 1.34 | -2.43 | 1.83 | 0.50 |
| 2017 | 0.44 | 2.48 | -2.99 | 2.48 | -2.99 | 0.80 | -0.93 |
| 2018 | -0.10 | 1.18 | -3.60 | 1.18 | -3.60 | 0.17 | -1.42 |
| 2019 | 0.12 | 0.02 | -4.05 | 0.02 | -4.05 | 0.96 | -0.49 |
| 2020 | 0.74 | 2.77 | 1.40 | 2.77 | 1.40 | 2.43 | 1.95 |
| 2021 | 0.10 | 0.79 | -1.86 | 0.79 | -1.86 | 1.35 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.34

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 2.89% against 2.82%).
- Against the market: long side 1.34% a year (Sharpe 1.19), short side 1.48% (Sharpe 1.20; positive = its names lagged the market); long share 48%. Raw: long 9.22%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.08% | 1.09 | 0.32 |
| mid | 31% | 0.88% | 0.82 | 0.34 |
| high | 30% | 0.86% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.041% | 1.5% | 1925 |
| SEDG@2015-03-26 | SEDG | 0.040% | 1.4% | 1107 |
| HRIw@2016-06-20 | HRI | 0.040% | 1.4% | 877 |
| BE@2018-07-25 | BE | 0.036% | 1.3% | 410 |
| WYNw@2006-07-19 | TNL | 0.035% | 1.2% | 1952 |
| URI@2004-01-02 | URI | 0.035% | 1.2% | 1918 |
| PATK@2004-01-02 | PATK | 0.034% | 1.2% | 1143 |
| RLYP@2013-11-15 | RLYP | 0.031% | 1.1% | 308 |
| PCR@2004-01-02 | TPC | 0.031% | 1.1% | 1731 |
| Z@2011-07-20 | Z | -0.030% | -1.1% | 1540 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00126 | 193.5% | -0.2446% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00129 | 145.0% | 0.1874% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00181 | 99.8% | 0.1802% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1593% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00109 | 121.7% | 0.1325% | 0.5% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00217 | 60.8% | 0.1317% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00115 | 112.4% | -0.1294% | -0.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00169 | 72.5% | 0.1225% | 0.4% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00182 | 67.1% | -0.1224% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00132 | 89.7% | -0.1185% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.27 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **50,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
