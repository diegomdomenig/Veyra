# r2_sh4_svr_trend__s42_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), volume-weighted short window, the earnings-reaction days (the five sessions from each release) out of every input.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.44 / 1.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.06 |
| residual Sharpe after momentum and reversal | 1.19 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 1.22 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 3.97 | 3.36 |
| P&L t-stat, gross, unsmoothed | 4.14 | 3.45 |
| Sharpe, gross, best-net half-life | 0.99 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.19** | -0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.26 | 1.19 | -0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | -0.11 | -0.03 | 0.06 | -0.12 | -0.01 | -0.13 | -0.07 | 0.15 | -0.04 | 0.03 | 0.01 | 0.03 | -0.02 | 0.08 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 1.26 | 0.01% | 1.17% | 9.3% |
| 2 | 0.23 | 1.12 | 0.26% | 0.75% | 6.0% |
| 5 | 0.23 | 1.00 | 0.26% | 0.62% | 4.9% |
| 10 | 0.21 | 0.91 | 0.24% | 0.54% | 4.3% |
| 20 | 0.28 | 0.90 | 0.32% | 0.47% | 3.7% |
| 40 | 0.43 | 0.98 | 0.52% | 0.41% | 3.3% |
| 60 | 0.48 | 0.99 | 0.60% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 | 0.16 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.05 | 0.45 | 2.05 | 0.45 | 2.14 | 1.58 |
| 2013 | 0.56 | 2.51 | 0.81 | 2.51 | 0.81 | -0.45 | -1.03 |
| 2014 | 0.59 | 2.89 | 1.24 | 2.89 | 1.24 | 1.28 | 0.63 |
| 2015 | 0.08 | 0.55 | -0.81 | 0.55 | -0.81 | -0.68 | -1.23 |
| 2016 | 0.26 | 1.54 | 0.29 | 1.54 | 0.29 | 2.25 | 1.73 |
| 2017 | -0.09 | 1.35 | -0.18 | 1.35 | -0.18 | 1.47 | 0.87 |
| 2018 | 0.24 | 1.02 | -0.29 | 1.02 | -0.29 | 0.96 | 0.38 |
| 2019 | 0.11 | 0.25 | -0.92 | 0.25 | -0.92 | 1.42 | 0.88 |
| 2020 | 0.05 | 0.50 | -0.30 | 0.50 | -0.30 | 0.20 | -0.19 |
| 2021 | 0.14 | 1.35 | 0.33 | 1.35 | 0.33 | 1.75 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: -7% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 1.59% against 1.43%).
- Against the market: long side 0.84% a year (Sharpe 1.33), short side 0.60% (Sharpe 0.96; positive = its names lagged the market); long share 58%. Raw: long 8.70%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.28% | 0.40 | 0.33 |
| mid | 37% | 0.52% | 0.74 | 0.34 |
| high | 44% | 0.62% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.051% | -3.5% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.030% | -2.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.028% | -1.9% | 2328 |
| ZGNX@2010-11-23 | ZGNX | -0.027% | -1.9% | 1574 |
| ESPR@2013-06-26 | ESPR | -0.026% | -1.8% | 1762 |
| EAT@2004-01-02 | EAT | -0.025% | -1.8% | 2517 |
| X@2004-01-02 | X | 0.024% | 1.7% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.024% | -1.7% | 2053 |
| CMTL@2004-01-02 | CMTL | 0.023% | 1.6% | 2517 |
| SM@2004-01-02 | SM | 0.023% | 1.6% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2130% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1460% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1442% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1277% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00084 | 145.0% | -0.1212% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00103 | 114.4% | 0.1173% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00083 | 130.0% | 0.1074% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00080 | 121.7% | -0.0968% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00068 | 140.1% | -0.0946% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 130.4% | -0.0921% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.20 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **61,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
