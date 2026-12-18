# r2_sh4_svr_trend__s42_vw

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), the short window's mean is the volume-weighted Q_42.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.33 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 11% / -11% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.98 |
| residual Sharpe after momentum and reversal | 1.08 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.15 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 3.83 | 3.19 |
| P&L t-stat, gross, unsmoothed | 3.71 | 3.16 |
| Sharpe, gross, best-net half-life | 0.92 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.08** | 0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.14 | 1.08 | 0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.12 | -0.03 | 0.06 | -0.13 | 0.01 | -0.12 | -0.06 | 0.17 | -0.05 | 0.02 | 0.01 | 0.03 | -0.01 | 0.09 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 1.14 | -0.08% | 1.15% | 9.2% |
| 2 | 0.13 | 0.99 | 0.15% | 0.74% | 5.9% |
| 5 | 0.11 | 0.86 | 0.13% | 0.61% | 4.9% |
| 10 | 0.09 | 0.77 | 0.11% | 0.53% | 4.2% |
| 20 | 0.18 | 0.78 | 0.21% | 0.46% | 3.7% |
| 40 | 0.34 | 0.88 | 0.42% | 0.41% | 3.2% |
| 60 | 0.42 | 0.92 | 0.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.82 | 0.28 | 1.82 | 0.28 | 2.15 | 1.59 |
| 2013 | 0.57 | 1.98 | 0.34 | 1.98 | 0.34 | -0.44 | -1.02 |
| 2014 | 0.65 | 3.05 | 1.45 | 3.05 | 1.45 | 1.33 | 0.70 |
| 2015 | 0.06 | 0.24 | -1.08 | 0.24 | -1.08 | -0.64 | -1.19 |
| 2016 | 0.26 | 1.43 | 0.21 | 1.43 | 0.21 | 2.08 | 1.58 |
| 2017 | -0.07 | 1.20 | -0.29 | 1.20 | -0.29 | 1.42 | 0.83 |
| 2018 | 0.21 | 1.02 | -0.25 | 1.02 | -0.25 | 1.03 | 0.46 |
| 2019 | 0.11 | 0.25 | -0.87 | 0.25 | -0.87 | 1.26 | 0.72 |
| 2020 | 0.04 | 0.26 | -0.52 | 0.26 | -0.52 | -0.06 | -0.44 |
| 2021 | 0.16 | 1.50 | 0.49 | 1.50 | 0.49 | 1.71 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 1.49% against 1.32%).
- Against the market: long side 0.80% a year (Sharpe 1.27), short side 0.52% (Sharpe 0.82; positive = its names lagged the market); long share 61%. Raw: long 8.66%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.27% | 0.39 | 0.33 |
| mid | 38% | 0.50% | 0.70 | 0.34 |
| high | 41% | 0.55% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.051% | -3.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.033% | -2.5% | 2328 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -2.3% | 1574 |
| IRBT@2005-11-09 | IRBT | -0.028% | -2.2% | 2517 |
| X@2004-01-02 | X | 0.027% | 2.1% | 2517 |
| EAT@2004-01-02 | EAT | -0.025% | -1.9% | 2517 |
| CYH@2004-01-02 | CYH | 0.025% | 1.9% | 1699 |
| ESPR@2013-06-26 | ESPR | -0.025% | -1.9% | 1762 |
| WFR@2004-01-02 | SUNE | -0.024% | -1.9% | 671 |
| CMTL@2004-01-02 | CMTL | 0.024% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2069% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1682% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1431% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00042 | 281.1% | -0.1194% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00081 | 145.0% | -0.1174% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00098 | 114.4% | 0.1125% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00091 | 121.7% | -0.1104% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1057% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00061 | 168.1% | -0.1019% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00068 | 140.1% | -0.0958% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.24 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **61,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
