# r2_sh4_svr_trend__s84

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (84, 252) (window curve between 63 and 126).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.98 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.14 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.80 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.99 | 0.75 |
| residual Sharpe after momentum and reversal | 0.98 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.83 |
| rank IC x 100 | 0.07 | 0.11 |
| IC t-stat | 1.19 | 1.41 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.41 |
| Sharpe, gross, best-net half-life | 1.11 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.39 |
| best-net half-life | 40 | 20 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.11 | **0.98** | 0.04 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.99 | 0.86 | 0.03 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.08 | -0.02 | 0.01 | 0.14 | 0.11 | -0.13 | -0.07 | 0.09 | -0.08 | 0.00 | -0.06 | 0.02 | 0.08 | 0.09 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.99 | 0.19% | 0.72% | 5.7% |
| 2 | 0.34 | 0.97 | 0.39% | 0.49% | 3.9% |
| 5 | 0.42 | 1.00 | 0.49% | 0.42% | 3.4% |
| 10 | 0.50 | 1.04 | 0.57% | 0.38% | 3.0% |
| 20 | 0.58 | 1.10 | 0.67% | 0.35% | 2.8% |
| 40 | 0.61 | 1.11 | 0.72% | 0.33% | 2.6% |
| 60 | 0.57 | 1.05 | 0.67% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.56 | 2.01 | 1.76 | 0.67 | 2.56 | 2.01 |
| 2013 | 0.01 | -0.65 | -1.23 | -0.47 | -1.59 | -0.65 | -1.23 |
| 2014 | 0.36 | 0.36 | -0.22 | 1.58 | 0.51 | 0.36 | -0.22 |
| 2015 | -0.18 | -0.54 | -1.16 | -0.68 | -1.70 | -0.54 | -1.16 |
| 2016 | 0.09 | 1.98 | 1.49 | 1.45 | 0.63 | 1.98 | 1.49 |
| 2017 | -0.13 | 2.58 | 2.05 | 1.58 | 0.62 | 2.58 | 2.05 |
| 2018 | 0.02 | 0.55 | 0.01 | 0.89 | -0.04 | 0.55 | 0.01 |
| 2019 | 0.08 | 1.33 | 0.79 | 1.14 | 0.27 | 1.33 | 0.79 |
| 2020 | 0.19 | 0.64 | 0.28 | 0.60 | 0.11 | 0.64 | 0.28 |
| 2021 | 0.03 | 2.26 | 1.79 | 2.29 | 1.58 | 2.26 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.11

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.29% against 1.29%).
- Against the market: long side 0.48% a year (Sharpe 0.69), short side 0.83% (Sharpe 1.29; positive = its names lagged the market); long share 37%. Raw: long 8.34%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.32 |
| mid | 60% | 0.77% | 0.99 | 0.34 |
| high | 40% | 0.51% | 0.81 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.050% | 3.8% | 1340 |
| CDIS@2004-01-02 | HLX | -0.030% | -2.3% | 1968 |
| MGNX@2013-10-10 | MGNX | 0.028% | 2.2% | 1742 |
| RDFN@2017-07-28 | RDFN | 0.027% | 2.1% | 861 |
| IMMU@2004-01-02 |  | 0.027% | 2.1% | 926 |
| CROX@2006-02-08 | CROX | 0.027% | 2.1% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.025% | -2.0% | 442 |
| SOLR@2008-07-24 |  | -0.025% | -1.9% | 506 |
| ADPT@2014-06-25 | ADPT | -0.024% | -1.8% | 442 |
| ADNT@2016-10-31 | ADNT | 0.024% | 1.8% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2121% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2112% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00115 | 145.0% | -0.1662% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1591% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00121 | 110.5% | -0.1337% | -1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00117 | 109.7% | -0.1289% | -1.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00132 | -92.8% | -0.1224% | -0.9% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00081 | 140.1% | 0.1141% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00131 | 87.3% | -0.1140% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00129 | 85.8% | -0.1104% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.99

- Top 1% of name-days: 5% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.25% against 1.16%).
- Against the market: long side 0.46% a year (Sharpe 0.69), short side 0.72% (Sharpe 1.15; positive = its names lagged the market); long share 39%. Raw: long 8.31%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.14% | -0.19 | 0.32 |
| mid | 63% | 0.73% | 0.99 | 0.34 |
| high | 50% | 0.58% | 0.92 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.033% | -2.8% | 2517 |
| IMMU@2004-01-02 |  | 0.029% | 2.5% | 926 |
| YELL@2004-01-02 | YRCW | 0.028% | 2.4% | 1386 |
| ESPR@2013-06-26 | ESPR | -0.027% | -2.3% | 1762 |
| X@2004-01-02 | X | 0.026% | 2.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.025% | 2.1% | 1742 |
| ASPS@2009-08-10 | ASPS | 0.024% | 2.0% | 2223 |
| CCw@2015-06-19 | CC | 0.023% | 2.0% | 1385 |
| CWEI@2004-01-02 |  | 0.023% | 2.0% | 1340 |
| CDIS@2004-01-02 | HLX | -0.021% | -1.8% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1840% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1807% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00079 | 199.7% | 0.1573% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1560% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1394% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1385% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1287% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00101 | 121.7% | -0.1233% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00041 | 281.1% | -0.1159% | -1.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00119 | -92.8% | -0.1103% | -0.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.13 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **62,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
