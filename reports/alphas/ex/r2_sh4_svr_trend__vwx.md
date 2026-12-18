# r2_sh4_svr_trend__vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), volume-weighted short window, the earnings-reaction days out.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.87 |
| residual Sharpe after momentum and reversal | 0.91 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.04 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 2.85 | 2.46 |
| P&L t-stat, gross, unsmoothed | 3.16 | 2.76 |
| Sharpe, gross, best-net half-life | 1.01 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.91** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.02 | 0.91 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.15 | -0.14 | -0.02 | 0.06 | -0.15 | -0.01 | -0.13 | -0.05 | 0.18 | -0.04 | 0.01 | 0.02 | 0.01 | -0.03 | 0.11 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 1.02 | -0.98% | 1.84% | 14.6% |
| 2 | -0.37 | 0.89 | -0.41% | 1.15% | 9.1% |
| 5 | -0.16 | 0.88 | -0.18% | 0.92% | 7.3% |
| 10 | -0.01 | 0.87 | -0.02% | 0.76% | 6.1% |
| 20 | 0.15 | 0.90 | 0.18% | 0.63% | 5.0% |
| 40 | 0.34 | 0.97 | 0.43% | 0.53% | 4.2% |
| 60 | 0.45 | 1.01 | 0.58% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.12 | 0.13 | 0.13 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.17 | 0.16 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.53 | 0.30 | 2.53 | 0.30 | 2.79 | 2.14 |
| 2013 | 0.56 | 2.50 | -0.10 | 2.50 | -0.10 | -0.11 | -0.79 |
| 2014 | 0.77 | 3.68 | 1.42 | 3.68 | 1.42 | 1.53 | 0.89 |
| 2015 | 0.17 | 1.27 | -0.89 | 1.27 | -0.89 | -0.54 | -1.12 |
| 2016 | -0.05 | 0.32 | -1.64 | 0.32 | -1.64 | 2.12 | 1.51 |
| 2017 | -0.01 | 1.70 | -0.66 | 1.70 | -0.66 | 1.21 | 0.54 |
| 2018 | -0.07 | -0.11 | -2.07 | -0.11 | -2.07 | 0.89 | 0.26 |
| 2019 | 0.03 | -0.17 | -2.01 | -0.17 | -2.01 | 1.48 | 0.90 |
| 2020 | -0.10 | 0.38 | -0.91 | 0.38 | -0.91 | -0.20 | -0.63 |
| 2021 | -0.02 | -0.35 | -1.85 | -0.35 | -1.85 | 1.71 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 4% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 1.29% against 1.11%).
- Against the market: long side 0.82% a year (Sharpe 1.38), short side 0.30% (Sharpe 0.48; positive = its names lagged the market); long share 73%. Raw: long 8.69%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.17% | 0.25 | 0.33 |
| mid | 39% | 0.44% | 0.65 | 0.34 |
| high | 45% | 0.50% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.038% | -3.4% | 2517 |
| TDSC@2004-01-02 | DDD | -0.024% | -2.2% | 2434 |
| AGIO@2013-07-24 | AGIO | 0.024% | 2.2% | 1868 |
| BBBY@2004-01-02 | BBBY | 0.024% | 2.1% | 2496 |
| APA@2004-01-02 | APA | -0.024% | -2.1% | 2496 |
| ZGNX@2010-11-23 | ZGNX | -0.024% | -2.1% | 1574 |
| CTMX@2015-10-08 | CTMX | -0.023% | -2.1% | 946 |
| IRBT@2005-11-09 | IRBT | -0.023% | -2.1% | 2517 |
| AERI@2013-10-25 | AERI | 0.023% | 2.1% | 1723 |
| SNTA@2007-02-06 | MDGL | -0.023% | -2.1% | 1319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2215% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2113% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1779% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1600% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00086 | 170.8% | 0.1470% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1421% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00086 | 145.0% | -0.1242% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00108 | 114.4% | 0.1235% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00072 | 130.0% | 0.0934% | 0.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00104 | 86.9% | 0.0903% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.16 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **62,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
