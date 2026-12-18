# r2_sh4_svr_trend__s42_z

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), z transform.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.71 |
| residual Sharpe after momentum and reversal | 0.81 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.87 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.05 | 1.87 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.33 |
| Sharpe, gross, best-net half-life | 0.88 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.81** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.89 | 0.81 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.04 | -0.02 | 0.02 | 0.10 | 0.07 | -0.13 | -0.08 | 0.12 | -0.06 | -0.01 | -0.06 | -0.01 | 0.05 | 0.10 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.89 | -0.32% | 1.16% | 9.2% |
| 2 | -0.02 | 0.81 | -0.02% | 0.75% | 5.9% |
| 5 | 0.04 | 0.76 | 0.05% | 0.62% | 4.9% |
| 10 | 0.08 | 0.73 | 0.09% | 0.53% | 4.2% |
| 20 | 0.18 | 0.76 | 0.21% | 0.46% | 3.7% |
| 40 | 0.32 | 0.84 | 0.40% | 0.41% | 3.2% |
| 60 | 0.40 | 0.88 | 0.52% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.79 | -0.77 | 0.79 | -0.77 | 1.59 | 1.01 |
| 2013 | 0.37 | 1.30 | -0.31 | 1.30 | -0.31 | -1.01 | -1.62 |
| 2014 | 0.57 | 2.58 | 1.07 | 2.58 | 1.07 | 1.06 | 0.46 |
| 2015 | -0.06 | -0.36 | -1.63 | -0.36 | -1.63 | -1.01 | -1.60 |
| 2016 | 0.14 | 1.37 | 0.23 | 1.37 | 0.23 | 2.07 | 1.58 |
| 2017 | -0.20 | 0.79 | -0.56 | 0.79 | -0.56 | 1.53 | 0.97 |
| 2018 | 0.17 | 1.08 | -0.16 | 1.08 | -0.16 | 1.10 | 0.52 |
| 2019 | 0.01 | -0.23 | -1.32 | -0.23 | -1.32 | 0.85 | 0.30 |
| 2020 | 0.04 | 0.48 | -0.22 | 0.48 | -0.22 | 0.38 | 0.04 |
| 2021 | 0.12 | 1.81 | 0.83 | 1.81 | 0.83 | 2.21 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -3% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.28% against 1.09%).
- Against the market: long side 0.65% a year (Sharpe 0.92), short side 0.45% (Sharpe 0.67; positive = its names lagged the market); long share 59%. Raw: long 8.51%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.09% | -0.12 | 0.32 |
| mid | 52% | 0.57% | 0.74 | 0.34 |
| high | 56% | 0.61% | 0.92 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.047% | -4.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.036% | -3.3% | 1574 |
| IRBT@2005-11-09 | IRBT | -0.032% | -3.0% | 2517 |
| X@2004-01-02 | X | 0.031% | 2.9% | 2517 |
| CYH@2004-01-02 | CYH | 0.025% | 2.3% | 1699 |
| AVII@2004-01-02 | SRPT | -0.025% | -2.3% | 2328 |
| CMTL@2004-01-02 | CMTL | 0.025% | 2.3% | 2517 |
| CSIQ@2006-11-09 | CSIQ | -0.025% | -2.3% | 2142 |
| ESPR@2013-06-26 | ESPR | -0.024% | -2.2% | 1762 |
| APA@2004-01-02 | APA | -0.024% | -2.2% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2226% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1823% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1487% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00121 | 114.4% | 0.1383% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1348% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1310% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00095 | 130.0% | 0.1233% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00110 | 110.5% | -0.1210% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00128 | 92.4% | -0.1186% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1168% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **61,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
