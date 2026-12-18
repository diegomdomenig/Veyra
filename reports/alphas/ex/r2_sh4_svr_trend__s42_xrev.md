# r2_sh4_svr_trend__s42_xrev

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), T residual (cross-sectional OLS among members, inputs winsorised) on RR_42 / sigma, RR_21 / sigma and RR_5 / sigma: the trend net of the price moves it follows.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.94 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.83 | 0.66 |
| residual Sharpe after momentum and reversal | 0.75 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.71 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.12 | 1.83 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.11 |
| Sharpe, gross, best-net half-life | 0.88 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.75** | 0.08 | 0.02 | 0.08 |
| unsmoothed (h0) | 0.83 | 0.79 | 0.03 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.06 | -0.04 | 0.01 | 0.07 | 0.23 | -0.11 | -0.02 | 0.15 | -0.10 | -0.07 | -0.11 | -0.05 | 0.07 | 0.14 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.83 | -0.50% | 1.20% | 9.6% |
| 2 | -0.10 | 0.76 | -0.11% | 0.73% | 5.8% |
| 5 | -0.02 | 0.72 | -0.02% | 0.60% | 4.8% |
| 10 | 0.03 | 0.70 | 0.03% | 0.52% | 4.1% |
| 20 | 0.12 | 0.73 | 0.14% | 0.46% | 3.6% |
| 40 | 0.29 | 0.83 | 0.36% | 0.41% | 3.2% |
| 60 | 0.37 | 0.88 | 0.47% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.12 | 0.13 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.26 | 0.67 | 0.48 | -1.24 | 1.26 | 0.67 |
| 2013 | 0.39 | -0.71 | -1.32 | 1.63 | 0.01 | -0.71 | -1.32 |
| 2014 | 0.58 | 0.97 | 0.36 | 2.81 | 1.14 | 0.97 | 0.36 |
| 2015 | 0.06 | -0.37 | -0.97 | -0.03 | -1.36 | -0.37 | -0.97 |
| 2016 | 0.06 | 1.65 | 1.13 | 0.99 | -0.23 | 1.65 | 1.13 |
| 2017 | -0.17 | 1.56 | 1.02 | 0.89 | -0.57 | 1.56 | 1.02 |
| 2018 | 0.16 | 0.98 | 0.38 | 0.83 | -0.49 | 0.98 | 0.38 |
| 2019 | -0.04 | 1.27 | 0.67 | -0.37 | -1.61 | 1.27 | 0.67 |
| 2020 | 0.06 | 0.10 | -0.24 | 0.27 | -0.54 | 0.10 | -0.24 |
| 2021 | 0.12 | 2.44 | 2.00 | 1.60 | 0.46 | 2.44 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 16% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.16% against 1.11%).
- Against the market: long side 0.46% a year (Sharpe 0.57), short side 0.67% (Sharpe 0.94; positive = its names lagged the market); long share 40%. Raw: long 8.31%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.08 | 0.32 |
| mid | 59% | 0.65% | 0.80 | 0.34 |
| high | 47% | 0.53% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.037% | 3.3% | 898 |
| CWEI@2004-01-02 |  | 0.036% | 3.2% | 1340 |
| ACAD@2004-05-27 | ACAD | -0.032% | -2.9% | 2217 |
| SQ@2015-11-19 | SQ | -0.031% | -2.8% | 1251 |
| IPOA@2017-09-29 | SPCE | -0.030% | -2.7% | 517 |
| X@2004-01-02 | X | 0.030% | 2.7% | 2517 |
| CLR@2007-05-15 | CLR | -0.029% | -2.6% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 2.5% | 1714 |
| AMC@2013-12-18 | AMC | 0.028% | 2.5% | 1435 |
| CDIS@2004-01-02 | HLX | -0.027% | -2.5% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2476% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00164 | 145.0% | -0.2384% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00061 | 295.4% | -0.1813% | -1.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00210 | 74.3% | -0.1561% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00139 | 95.2% | 0.1323% | 1.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00171 | -73.9% | -0.1264% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00135 | 92.4% | -0.1246% | -1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00134 | -92.8% | -0.1241% | -1.1% | yes |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00182 | 64.4% | -0.1174% | -1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00127 | 91.1% | -0.1158% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.10% against 0.95%).
- Against the market: long side 0.58% a year (Sharpe 0.92), short side 0.37% (Sharpe 0.58; positive = its names lagged the market); long share 61%. Raw: long 8.46%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.11% | -0.15 | 0.32 |
| mid | 53% | 0.51% | 0.69 | 0.34 |
| high | 58% | 0.55% | 0.89 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.044% | -4.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.037% | -3.9% | 1546 |
| X@2004-01-02 | X | 0.032% | 3.4% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.029% | -3.0% | 2517 |
| CCXI@2012-02-08 | CCXI | 0.023% | 2.4% | 450 |
| CMTL@2004-01-02 | CMTL | 0.023% | 2.4% | 2517 |
| APA@2004-01-02 | APA | -0.023% | -2.4% | 2468 |
| HEES@2006-01-31 | HEES | 0.022% | 2.3% | 2384 |
| IHP@2004-01-02 | DIN | 0.022% | 2.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.022% | -2.3% | 2295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1827% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1641% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00079 | 172.2% | -0.1355% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1300% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00086 | 145.0% | -0.1248% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 130.4% | -0.1172% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00095 | 120.1% | -0.1136% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00097 | 114.4% | 0.1108% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1023% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00034 | 295.4% | -0.1012% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.17 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **61,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
