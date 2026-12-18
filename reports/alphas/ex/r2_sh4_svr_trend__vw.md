# r2_sh4_svr_trend__vw

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), the short window's mean is the volume-weighted Q_21.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.90 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.14 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.80 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.91 | 0.78 |
| residual Sharpe after momentum and reversal | 0.90 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.94 |
| rank IC x 100 | 0.13 | 0.12 |
| IC t-stat | 2.39 | 1.96 |
| P&L t-stat, gross, unsmoothed | 2.84 | 2.47 |
| Sharpe, gross, best-net half-life | 0.98 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.98 | **0.90** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.81 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.18 | -0.14 | -0.02 | 0.06 | -0.16 | 0.00 | -0.12 | -0.04 | 0.20 | -0.05 | -0.00 | 0.02 | 0.00 | -0.02 | 0.12 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.91 | -1.05% | 1.82% | 14.4% |
| 2 | -0.41 | 0.83 | -0.46% | 1.14% | 9.0% |
| 5 | -0.18 | 0.84 | -0.21% | 0.91% | 7.3% |
| 10 | -0.04 | 0.82 | -0.05% | 0.76% | 6.0% |
| 20 | 0.12 | 0.84 | 0.14% | 0.62% | 4.9% |
| 40 | 0.31 | 0.92 | 0.39% | 0.53% | 4.2% |
| 60 | 0.43 | 0.98 | 0.57% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.11 | 0.12 | 0.13 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.15 | 0.16 | 0.17 | 0.18 | 0.17 | 0.19 | 0.19 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.79 | 2.16 | 2.57 | 0.39 | 2.79 | 2.16 |
| 2013 | 0.55 | -0.12 | -0.80 | 2.08 | -0.47 | -0.12 | -0.80 |
| 2014 | 0.82 | 1.58 | 0.96 | 4.01 | 1.87 | 1.58 | 0.96 |
| 2015 | 0.14 | -0.52 | -1.10 | 1.22 | -0.86 | -0.52 | -1.10 |
| 2016 | -0.07 | 1.98 | 1.39 | 0.16 | -1.75 | 1.98 | 1.39 |
| 2017 | -0.01 | 1.23 | 0.56 | 1.46 | -0.87 | 1.23 | 0.56 |
| 2018 | -0.17 | 0.90 | 0.27 | -0.42 | -2.31 | 0.90 | 0.27 |
| 2019 | 0.05 | 1.43 | 0.86 | 0.06 | -1.73 | 1.43 | 0.86 |
| 2020 | -0.15 | -0.32 | -0.74 | -0.01 | -1.28 | -0.32 | -0.74 |
| 2021 | -0.09 | 1.69 | 1.23 | -0.44 | -1.91 | 1.69 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.98

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.44% against 1.31%).
- Against the market: long side 0.78% a year (Sharpe 0.97), short side 0.55% (Sharpe 0.62; positive = its names lagged the market); long share 59%. Raw: long 8.63%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.37% | 0.43 | 0.34 |
| mid | 50% | 0.65% | 0.77 | 0.34 |
| high | 22% | 0.29% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.052% | -4.0% | 2014 |
| ESPR@2013-06-26 | ESPR | -0.038% | -2.9% | 1762 |
| CLR@2007-05-15 | CLR | -0.038% | -2.9% | 2517 |
| SGRY@2015-10-01 | SGRY | -0.037% | -2.8% | 464 |
| X@2004-01-02 | X | 0.035% | 2.7% | 2517 |
| YELL@2004-01-02 | YRCW | 0.033% | 2.5% | 1386 |
| TUP@2004-01-02 | TUP | 0.033% | 2.5% | 2368 |
| ACAD@2004-05-27 | ACAD | -0.033% | -2.5% | 2245 |
| GPRO@2014-06-26 | GPRO | 0.032% | 2.5% | 1244 |
| CCXI@2012-02-08 | CCXI | 0.030% | 2.3% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00187 | 281.1% | -0.5248% | -4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00130 | 199.7% | 0.2606% | 2.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00294 | 86.9% | 0.2554% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00169 | 145.0% | -0.2454% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2169% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00152 | 140.1% | -0.2127% | -1.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00292 | 61.9% | -0.1808% | -1.4% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00195 | -91.8% | 0.1789% | 1.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1687% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00140 | 114.4% | 0.1606% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: 0% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.20% against 1.01%).
- Against the market: long side 0.80% a year (Sharpe 1.33), short side 0.22% (Sharpe 0.35; positive = its names lagged the market); long share 78%. Raw: long 8.66%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.18% | 0.26 | 0.33 |
| mid | 40% | 0.41% | 0.60 | 0.34 |
| high | 42% | 0.42% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.036% | -3.5% | 2517 |
| TDSC@2004-01-02 | DDD | -0.025% | -2.5% | 2434 |
| ZGNX@2010-11-23 | ZGNX | -0.024% | -2.3% | 1574 |
| CTMX@2015-10-08 | CTMX | -0.024% | -2.3% | 946 |
| APA@2004-01-02 | APA | -0.023% | -2.3% | 2496 |
| CMTL@2004-01-02 | CMTL | 0.023% | 2.3% | 2517 |
| AERI@2013-10-25 | AERI | 0.023% | 2.2% | 1723 |
| AGIO@2013-07-24 | AGIO | 0.023% | 2.2% | 1868 |
| CZR@2012-02-08 |  | -0.022% | -2.2% | 1826 |
| ITMN@2004-01-02 |  | 0.022% | 2.2% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2220% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2088% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00117 | 146.0% | -0.1709% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1591% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00091 | 170.8% | 0.1548% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1524% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00105 | 114.4% | 0.1196% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00077 | 145.0% | -0.1120% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0956% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00078 | 121.7% | -0.0948% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.15 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **61,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
