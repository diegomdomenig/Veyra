# r2_sh4_svr_trend__s42_d

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), the plain change M_s - m_l, not scaled by the stock's own sd (is it the size of the change or its surprise?).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.80 |
| residual Sharpe after momentum and reversal | 0.91 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.96 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.98 | 1.80 |
| P&L t-stat, gross, unsmoothed | 3.35 | 2.64 |
| Sharpe, gross, best-net half-life | 0.90 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.91** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.99 | 0.91 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.04 | -0.02 | 0.01 | 0.10 | 0.07 | -0.13 | -0.07 | 0.12 | -0.07 | -0.01 | -0.06 | -0.00 | 0.06 | 0.09 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.99 | -0.21% | 1.10% | 8.7% |
| 2 | 0.05 | 0.89 | 0.06% | 0.71% | 5.7% |
| 5 | 0.08 | 0.83 | 0.09% | 0.60% | 4.7% |
| 10 | 0.10 | 0.78 | 0.12% | 0.52% | 4.1% |
| 20 | 0.19 | 0.80 | 0.23% | 0.46% | 3.6% |
| 40 | 0.33 | 0.87 | 0.41% | 0.41% | 3.2% |
| 60 | 0.40 | 0.90 | 0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.97 | -0.67 | 0.97 | -0.67 | 1.63 | 1.04 |
| 2013 | 0.38 | 1.54 | -0.13 | 1.54 | -0.13 | -0.90 | -1.53 |
| 2014 | 0.56 | 2.36 | 0.88 | 2.36 | 0.88 | 0.80 | 0.20 |
| 2015 | -0.09 | -0.49 | -1.80 | -0.49 | -1.80 | -1.08 | -1.68 |
| 2016 | 0.11 | 1.47 | 0.30 | 1.47 | 0.30 | 1.96 | 1.44 |
| 2017 | -0.18 | 0.92 | -0.45 | 0.92 | -0.45 | 1.58 | 1.01 |
| 2018 | 0.16 | 1.28 | 0.02 | 1.28 | 0.02 | 1.09 | 0.51 |
| 2019 | 0.02 | -0.05 | -1.16 | -0.05 | -1.16 | 0.97 | 0.41 |
| 2020 | 0.05 | 0.58 | -0.13 | 0.58 | -0.13 | 0.52 | 0.17 |
| 2021 | 0.11 | 1.99 | 0.99 | 1.99 | 0.99 | 2.22 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.31% against 1.14%).
- Against the market: long side 0.68% a year (Sharpe 1.04), short side 0.46% (Sharpe 0.74; positive = its names lagged the market); long share 59%. Raw: long 8.54%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.08 | 0.35 |
| mid | 57% | 0.65% | 0.89 | 0.34 |
| high | 48% | 0.55% | 0.93 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.040% | -3.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -3.1% | 1574 |
| X@2004-01-02 | X | 0.026% | 2.3% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.026% | -2.3% | 2517 |
| CCXI@2012-02-08 | CCXI | 0.025% | 2.2% | 483 |
| AVII@2004-01-02 | SRPT | -0.024% | -2.1% | 2328 |
| CMTL@2004-01-02 | CMTL | 0.023% | 2.0% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.023% | -2.0% | 1762 |
| APYw@2018-04-27 |  | 0.022% | 2.0% | 291 |
| CYH@2004-01-02 | CYH | 0.022% | 1.9% | 1699 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1929% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1435% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1395% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1367% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1362% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1344% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00103 | 114.4% | 0.1174% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00101 | 110.5% | -0.1114% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 130.4% | -0.1057% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00087 | 120.1% | -0.1041% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **61,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
