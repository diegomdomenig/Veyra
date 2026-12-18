# r2_sh4_svr_trend__s42_xeaq

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), q* without the earnings-reaction days.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 0.86 |
| residual Sharpe after momentum and reversal | 0.97 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.01 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.14 | 1.90 |
| P&L t-stat, gross, unsmoothed | 3.59 | 2.81 |
| Sharpe, gross, best-net half-life | 0.92 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **0.97** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.06 | 0.97 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.04 | -0.02 | 0.02 | 0.10 | 0.07 | -0.13 | -0.07 | 0.11 | -0.07 | -0.00 | -0.06 | -0.00 | 0.05 | 0.09 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 1.06 | -0.16% | 1.13% | 9.0% |
| 2 | 0.11 | 0.97 | 0.13% | 0.73% | 5.8% |
| 5 | 0.16 | 0.91 | 0.18% | 0.60% | 4.8% |
| 10 | 0.17 | 0.85 | 0.19% | 0.53% | 4.2% |
| 20 | 0.24 | 0.85 | 0.28% | 0.46% | 3.7% |
| 40 | 0.36 | 0.91 | 0.45% | 0.41% | 3.3% |
| 60 | 0.42 | 0.92 | 0.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.11 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.22 | -0.43 | 1.22 | -0.43 | 1.67 | 1.08 |
| 2013 | 0.39 | 1.81 | 0.14 | 1.81 | 0.14 | -0.94 | -1.56 |
| 2014 | 0.54 | 2.36 | 0.83 | 2.36 | 0.83 | 0.90 | 0.29 |
| 2015 | -0.06 | -0.36 | -1.68 | -0.36 | -1.68 | -1.05 | -1.65 |
| 2016 | 0.12 | 1.56 | 0.34 | 1.56 | 0.34 | 2.14 | 1.63 |
| 2017 | -0.18 | 1.10 | -0.32 | 1.10 | -0.32 | 1.69 | 1.12 |
| 2018 | 0.18 | 1.19 | -0.10 | 1.19 | -0.10 | 0.87 | 0.29 |
| 2019 | -0.01 | -0.19 | -1.33 | -0.19 | -1.33 | 0.97 | 0.40 |
| 2020 | 0.06 | 0.73 | -0.00 | 0.73 | -0.00 | 0.56 | 0.20 |
| 2021 | 0.11 | 1.90 | 0.88 | 1.90 | 0.88 | 2.19 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 1.38% against 1.22%).
- Against the market: long side 0.71% a year (Sharpe 1.12), short side 0.51% (Sharpe 0.81; positive = its names lagged the market); long share 58%. Raw: long 8.58%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.02 | 0.32 |
| mid | 51% | 0.62% | 0.85 | 0.34 |
| high | 50% | 0.61% | 0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.043% | -3.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.032% | -2.6% | 1574 |
| IRBT@2005-11-09 | IRBT | -0.030% | -2.5% | 2517 |
| X@2004-01-02 | X | 0.026% | 2.1% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.024% | 2.0% | 2181 |
| ESPR@2013-06-26 | ESPR | -0.024% | -2.0% | 1762 |
| CYH@2004-01-02 | CYH | 0.023% | 1.9% | 1699 |
| CMTL@2004-01-02 | CMTL | 0.023% | 1.9% | 2517 |
| EAT@2004-01-02 | EAT | -0.022% | -1.8% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.022% | -1.8% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1913% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1452% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1327% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1203% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00102 | 114.4% | 0.1161% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00064 | 172.2% | -0.1103% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00091 | 120.1% | -0.1091% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00098 | 110.5% | -0.1079% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1067% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00036 | 295.4% | -0.1060% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.15 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **60,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
