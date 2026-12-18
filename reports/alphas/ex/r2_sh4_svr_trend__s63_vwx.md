# r2_sh4_svr_trend__s63_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), volume-weighted short window, the earnings-reaction days out.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.28 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 1.01 |
| residual Sharpe after momentum and reversal | 1.03 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.15 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 3.09 | 2.77 |
| P&L t-stat, gross, unsmoothed | 3.68 | 3.23 |
| Sharpe, gross, best-net half-life | 1.04 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.43 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.03** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.14 | 1.03 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.08 | -0.04 | 0.06 | -0.08 | -0.00 | -0.13 | -0.08 | 0.12 | -0.05 | 0.05 | 0.02 | 0.05 | 0.00 | 0.07 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 1.14 | 0.18% | 0.88% | 7.0% |
| 2 | 0.29 | 1.02 | 0.34% | 0.59% | 4.6% |
| 5 | 0.30 | 0.94 | 0.34% | 0.49% | 3.9% |
| 10 | 0.34 | 0.93 | 0.39% | 0.43% | 3.4% |
| 20 | 0.44 | 0.99 | 0.51% | 0.39% | 3.1% |
| 40 | 0.54 | 1.05 | 0.64% | 0.35% | 2.8% |
| 60 | 0.55 | 1.04 | 0.65% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.16 | 0.15 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.21 | 0.99 | 2.21 | 0.99 | 2.51 | 1.97 |
| 2013 | 0.35 | 1.16 | -0.15 | 1.16 | -0.15 | -0.41 | -0.94 |
| 2014 | 0.44 | 1.97 | 0.64 | 1.97 | 0.64 | 0.66 | 0.09 |
| 2015 | -0.13 | -0.42 | -1.50 | -0.42 | -1.50 | -0.45 | -1.00 |
| 2016 | 0.24 | 2.19 | 1.20 | 2.19 | 1.20 | 2.32 | 1.83 |
| 2017 | -0.10 | 0.98 | -0.18 | 0.98 | -0.18 | 2.21 | 1.68 |
| 2018 | 0.17 | 1.06 | -0.04 | 1.06 | -0.04 | 0.47 | -0.06 |
| 2019 | 0.09 | 0.72 | -0.28 | 0.72 | -0.28 | 1.36 | 0.85 |
| 2020 | 0.18 | 0.53 | -0.07 | 0.53 | -0.07 | 0.26 | -0.12 |
| 2021 | 0.14 | 1.79 | 0.97 | 1.79 | 0.97 | 1.87 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 1.45% against 1.31%).
- Against the market: long side 0.68% a year (Sharpe 1.06), short side 0.65% (Sharpe 1.03; positive = its names lagged the market); long share 51%. Raw: long 8.53%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.23% | 0.31 | 0.33 |
| mid | 38% | 0.50% | 0.71 | 0.34 |
| high | 45% | 0.59% | 0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.046% | -3.5% | 2517 |
| IMMU@2004-01-02 |  | 0.031% | 2.4% | 926 |
| IRBT@2005-11-09 | IRBT | -0.028% | -2.1% | 2517 |
| X@2004-01-02 | X | 0.027% | 2.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.026% | -2.0% | 2328 |
| APYw@2018-04-27 |  | 0.025% | 1.9% | 293 |
| ACAD@2004-05-27 | ACAD | -0.025% | -1.9% | 2245 |
| HEES@2006-01-31 | HEES | 0.025% | 1.9% | 2412 |
| ESPR@2013-06-26 | ESPR | -0.024% | -1.9% | 1762 |
| ITMN@2004-01-02 |  | 0.023% | 1.7% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1978% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00109 | 170.8% | 0.1867% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1740% | -1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1098% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00101 | 108.0% | 0.1093% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1060% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00073 | 145.0% | -0.1057% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00045 | 230.9% | 0.1041% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00060 | 171.6% | -0.1033% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00085 | 114.4% | 0.0973% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.16 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **62,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
