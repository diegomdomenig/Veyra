# r2_sh4_svr_trend__xeaq

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; T from q* without the earnings-reaction days (the five sessions from each release blanked).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.06 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 14% / -14% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.50 |
| residual Sharpe after momentum and reversal | 0.81 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.80 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.63 | 0.55 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.59 |
| Sharpe, gross, best-net half-life | 0.91 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.91 | **0.81** | 0.03 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.63 | 0.50 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.17 | -0.00 | -0.00 | 0.01 | 0.06 | 0.05 | -0.13 | -0.06 | 0.15 | -0.05 | -0.02 | -0.04 | -0.02 | 0.03 | 0.10 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.63 | -1.33% | 1.79% | 14.2% |
| 2 | -0.66 | 0.55 | -0.74% | 1.12% | 8.9% |
| 5 | -0.39 | 0.63 | -0.44% | 0.90% | 7.1% |
| 10 | -0.18 | 0.69 | -0.20% | 0.75% | 5.9% |
| 20 | 0.03 | 0.76 | 0.03% | 0.62% | 4.9% |
| 40 | 0.24 | 0.85 | 0.30% | 0.53% | 4.2% |
| 60 | 0.35 | 0.91 | 0.47% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | 0.02 | 0.04 | 0.07 | 0.08 | 0.08 | 0.09 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 2.11 | 1.44 | 1.74 | -0.49 | 2.11 | 1.44 |
| 2013 | 0.41 | -0.26 | -0.98 | 1.81 | -0.77 | -0.26 | -0.98 |
| 2014 | 0.69 | 1.05 | 0.48 | 3.31 | 1.18 | 1.05 | 0.48 |
| 2015 | -0.02 | -0.92 | -1.54 | -0.15 | -2.17 | -0.92 | -1.54 |
| 2016 | -0.21 | 1.99 | 1.39 | -0.23 | -2.10 | 1.99 | 1.39 |
| 2017 | -0.13 | 1.34 | 0.69 | 1.20 | -0.94 | 1.34 | 0.69 |
| 2018 | -0.13 | 0.98 | 0.34 | -0.20 | -2.10 | 0.98 | 0.34 |
| 2019 | -0.10 | 0.82 | 0.21 | -0.86 | -2.60 | 0.82 | 0.21 |
| 2020 | -0.11 | 0.17 | -0.22 | 0.52 | -0.67 | 0.17 | -0.22 |
| 2021 | -0.06 | 2.11 | 1.64 | -0.00 | -1.52 | 2.11 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.91

- Top 1% of name-days: 8% of the gross P&L (14% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.34% against 1.22%).
- Against the market: long side 0.70% a year (Sharpe 0.79), short side 0.54% (Sharpe 0.64; positive = its names lagged the market); long share 56%. Raw: long 8.55%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.33 |
| mid | 60% | 0.73% | 0.82 | 0.34 |
| high | 39% | 0.47% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.064% | -5.3% | 2014 |
| GME@2004-01-02 | GME | -0.043% | -3.5% | 2285 |
| YELL@2004-01-02 | YRCW | 0.039% | 3.2% | 1386 |
| CLR@2007-05-15 | CLR | -0.038% | -3.1% | 2517 |
| IMMU@2004-01-02 |  | 0.036% | 3.0% | 926 |
| SGRY@2015-10-01 | SGRY | -0.036% | -3.0% | 464 |
| ESPR@2013-06-26 | ESPR | -0.035% | -2.9% | 1762 |
| X@2004-01-02 | X | 0.035% | 2.9% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.034% | -2.8% | 610 |
| IPOA@2017-09-29 | SPCE | -0.030% | -2.5% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00227 | 281.1% | -0.6378% | -5.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00178 | 199.7% | 0.3550% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00208 | 140.1% | -0.2908% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00191 | 145.0% | -0.2773% | -2.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00308 | 86.9% | 0.2674% | 2.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00218 | 110.5% | -0.2412% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2237% | 1.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00326 | 61.9% | -0.2018% | -1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00243 | 74.3% | -0.1805% | -1.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00183 | -91.8% | 0.1679% | 1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 0.91% against 0.70%).
- Against the market: long side 0.61% a year (Sharpe 1.01), short side 0.10% (Sharpe 0.15; positive = its names lagged the market); long share 86%. Raw: long 8.48%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.21% | -0.28 | 0.32 |
| mid | 71% | 0.50% | 0.70 | 0.34 |
| high | 58% | 0.41% | 0.66 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.035% | -5.0% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.029% | 4.1% | 1868 |
| OSTK@2004-01-02 | OSTK | 0.028% | 4.0% | 2181 |
| APYw@2018-04-27 |  | 0.025% | 3.6% | 284 |
| BBBY@2004-01-02 | BBBY | 0.024% | 3.4% | 2496 |
| INSM@2004-01-02 | INSM | -0.024% | -3.4% | 2055 |
| HEES@2006-01-31 | HEES | 0.024% | 3.4% | 2412 |
| APA@2004-01-02 | APA | -0.023% | -3.3% | 2496 |
| TCBI@2004-01-02 | TCBI | -0.023% | -3.2% | 2517 |
| PII@2004-01-02 | PII | 0.023% | 3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2341% | -3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2213% | -3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1707% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00112 | 146.0% | -0.1639% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00087 | 171.6% | -0.1490% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1383% | 2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1200% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00104 | 114.4% | 0.1185% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00078 | 145.0% | -0.1130% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00055 | 199.7% | 0.1107% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.11 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **60,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
