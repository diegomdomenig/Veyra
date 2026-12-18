# r2_xs51_insider_vs_short__short_ctrl

Control: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; -1[build > 0] (1 + max(SHT, 0)) on every name (the bearish leg's short side without insiders); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -324% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.76 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.07 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | -0.12 |
| residual Sharpe after momentum and reversal | 0.01 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.06 |
| rank IC x 100 | 0.03 | 0.14 |
| IC t-stat | 0.49 | 2.12 |
| P&L t-stat, gross, unsmoothed | 0.31 | -0.37 |
| Sharpe, gross, best-net half-life | -0.17 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.01** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.01 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.19 | 0.00 | 0.06 | -0.47 | 0.09 | -0.15 | -0.05 | 0.11 | 0.01 | 0.09 | 0.08 | 0.08 | -0.11 | 0.31 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 0.10 | -2.02% | 1.89% | 15.0% |
| 2 | -1.52 | -0.05 | -1.85% | 1.54% | 12.2% |
| 5 | -1.42 | -0.25 | -1.86% | 1.29% | 10.3% |
| 10 | -1.29 | -0.35 | -1.84% | 1.09% | 8.7% |
| 20 | -1.10 | -0.36 | -1.72% | 0.90% | 7.2% |
| 40 | -0.82 | -0.27 | -1.44% | 0.72% | 5.7% |
| 60 | -0.64 | -0.17 | -1.20% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.03 | -0.04 | -0.04 | -0.05 | -0.06 | -0.06 | -0.12 | -0.11 | -0.07 | -0.07 | -0.06 | -0.04 | -0.04 | -0.02 | -0.03 | -0.02 | -0.04 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.63 | -0.96 | 1.63 | -0.96 | 1.15 | 0.54 |
| 2013 | 0.10 | 0.89 | -2.31 | 0.89 | -2.31 | -0.25 | -1.02 |
| 2014 | 0.27 | 2.55 | 0.07 | 2.55 | 0.07 | 0.72 | 0.06 |
| 2015 | 0.11 | 0.19 | -2.22 | 0.19 | -2.22 | 0.68 | 0.07 |
| 2016 | -0.07 | -0.87 | -3.27 | -0.87 | -3.27 | 0.60 | -0.02 |
| 2017 | -0.14 | 1.49 | -1.04 | 1.49 | -1.04 | 1.51 | 0.95 |
| 2018 | -0.19 | -0.51 | -2.43 | -0.51 | -2.43 | -1.00 | -1.59 |
| 2019 | 0.25 | -0.05 | -1.67 | -0.05 | -1.67 | 0.52 | -0.03 |
| 2020 | -0.01 | -1.44 | -2.50 | -1.44 | -2.50 | -3.23 | -3.57 |
| 2021 | 0.08 | -0.55 | -1.63 | -0.55 | -1.63 | 0.18 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -324% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.23% against 0.11%).
- Against the market: long side 0.20% a year (Sharpe 0.32), short side -0.10% (Sharpe -0.10; positive = its names lagged the market); long share 192%. Raw: long 8.07%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 458% | 0.52% | 0.55 | 0.32 |
| mid | -123% | -0.14% | -0.17 | 0.35 |
| high | -235% | -0.27% | -0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRGB@2004-01-02 | RRGB | 0.038% | 33.5% | 2517 |
| OMI@2004-01-02 | OMI | 0.037% | 32.6% | 2367 |
| CRC@2014-12-01 | CRC | 0.036% | 31.8% | 943 |
| PETD@2004-01-02 | PDCE | 0.033% | 28.8% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.033% | 28.7% | 1868 |
| CWH@2016-10-07 | CWH | -0.032% | -27.9% | 1070 |
| ASPS@2009-08-10 | ASPS | -0.031% | -27.5% | 2223 |
| TLRY@2018-07-19 | TLRY | -0.030% | -26.7% | 588 |
| CLR@2007-05-15 | CLR | -0.030% | -26.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -26.6% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00086 | 295.4% | -0.2552% | -22.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1651% | -14.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1623% | -14.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1362% | -12.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00063 | 199.7% | 0.1266% | 11.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00048 | 230.9% | -0.1109% | -9.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00090 | 120.1% | -0.1080% | -9.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00083 | 130.0% | 0.1078% | 9.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00108 | 95.2% | -0.1033% | -9.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00090 | 114.4% | 0.1031% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.12 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **66,369**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
