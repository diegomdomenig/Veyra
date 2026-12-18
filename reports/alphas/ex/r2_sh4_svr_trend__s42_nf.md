# r2_sh4_svr_trend__s42_nf

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), sd_l not floored (the catalogue's formula as written).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.81 |
| residual Sharpe after momentum and reversal | 0.92 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.96 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 2.01 | 1.83 |
| P&L t-stat, gross, unsmoothed | 3.37 | 2.64 |
| Sharpe, gross, best-net half-life | 0.92 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **0.92** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.00 | 0.92 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.04 | -0.02 | 0.02 | 0.09 | 0.08 | -0.12 | -0.07 | 0.12 | -0.07 | -0.01 | -0.06 | -0.00 | 0.05 | 0.09 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 1.00 | -0.20% | 1.11% | 8.8% |
| 2 | 0.07 | 0.91 | 0.08% | 0.72% | 5.7% |
| 5 | 0.11 | 0.85 | 0.13% | 0.60% | 4.8% |
| 10 | 0.13 | 0.80 | 0.15% | 0.52% | 4.2% |
| 20 | 0.21 | 0.81 | 0.25% | 0.46% | 3.6% |
| 40 | 0.35 | 0.88 | 0.42% | 0.41% | 3.2% |
| 60 | 0.42 | 0.92 | 0.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.15 | -0.46 | 1.15 | -0.46 | 1.74 | 1.14 |
| 2013 | 0.39 | 1.58 | -0.04 | 1.58 | -0.04 | -0.84 | -1.45 |
| 2014 | 0.56 | 2.42 | 0.90 | 2.42 | 0.90 | 0.91 | 0.29 |
| 2015 | -0.09 | -0.59 | -1.88 | -0.59 | -1.88 | -1.17 | -1.77 |
| 2016 | 0.12 | 1.50 | 0.34 | 1.50 | 0.34 | 2.08 | 1.58 |
| 2017 | -0.19 | 0.91 | -0.45 | 0.91 | -0.45 | 1.61 | 1.05 |
| 2018 | 0.17 | 1.19 | -0.06 | 1.19 | -0.06 | 1.11 | 0.52 |
| 2019 | -0.00 | -0.12 | -1.24 | -0.12 | -1.24 | 0.97 | 0.41 |
| 2020 | 0.04 | 0.63 | -0.09 | 0.63 | -0.09 | 0.44 | 0.09 |
| 2021 | 0.12 | 1.98 | 0.97 | 1.98 | 0.97 | 2.23 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.33% against 1.16%).
- Against the market: long side 0.65% a year (Sharpe 0.99), short side 0.51% (Sharpe 0.80; positive = its names lagged the market); long share 56%. Raw: long 8.51%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.08% | -0.11 | 0.32 |
| mid | 54% | 0.62% | 0.85 | 0.33 |
| high | 53% | 0.61% | 0.95 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.046% | -4.0% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -3.0% | 1574 |
| X@2004-01-02 | X | 0.034% | 2.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.029% | -2.5% | 2328 |
| IRBT@2005-11-09 | IRBT | -0.029% | -2.5% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.024% | -2.1% | 1762 |
| CYH@2004-01-02 | CYH | 0.024% | 2.0% | 1699 |
| CMTL@2004-01-02 | CMTL | 0.023% | 2.0% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.022% | 1.9% | 2181 |
| WFR@2004-01-02 | SUNE | -0.022% | -1.9% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2006% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1561% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00108 | 121.7% | -0.1317% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00074 | 172.2% | -0.1276% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00086 | 145.0% | -0.1240% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1152% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00097 | 110.5% | -0.1074% | -0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00089 | 120.1% | -0.1070% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1059% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00059 | 168.1% | -0.0991% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **61,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
