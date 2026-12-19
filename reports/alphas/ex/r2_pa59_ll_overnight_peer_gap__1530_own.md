# r2_pa59_ll_overnight_peer_gap__1530_own

Control, PA59 at 15:30, the own leg alone: minus the stock's residual from the close of t-1 to 15:30 of t / sd, on the same names.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.45 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.92 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.87 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 28.1% |
| cost-model cost a year | 9.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.98% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.58 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.26 |
| residual Sharpe after momentum and reversal | 0.45 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.61 |
| rank IC x 100 | 0.57 | 0.54 |
| IC t-stat | 3.17 | 2.60 |
| P&L t-stat, gross, unsmoothed | 1.63 | 0.79 |
| Sharpe, gross, best-net half-life | 0.57 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.23 |
| best-net half-life | 20 | 40 |
| style R² | 0.70 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.87 | **0.45** | -0.06 | 0.90 | 0.71 |
| unsmoothed (h0) | 0.59 | 0.33 | 0.04 | 0.27 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | 0.05 | -0.11 | 0.08 | 0.22 | -0.35 | -0.69 | -0.08 | -0.30 | 0.19 | 0.30 | 0.18 | 0.20 | -0.04 | 0.70 | -2.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.91 | 0.59 | -15.45% | 17.05% | 135.3% |
| 2 | -1.77 | 0.87 | -6.85% | 9.95% | 79.0% |
| 5 | -0.87 | 0.87 | -3.50% | 6.76% | 53.6% |
| 10 | -0.50 | 0.80 | -1.99% | 4.91% | 39.0% |
| 20 | -0.39 | 0.57 | -1.52% | 3.54% | 28.1% |
| 40 | -0.41 | 0.29 | -1.65% | 2.58% | 20.5% |
| 60 | -0.46 | 0.14 | -1.86% | 2.18% | 17.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | -0.07 | -0.07 | 0.07 | -0.21 | -0.14 | -0.02 | -0.06 | -0.04 | -0.21 | -0.10 | 0.08 | 0.08 | 0.13 | -0.15 | -0.14 | 0.05 | 0.02 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 1.55 | -2.26 | -0.35 | -11.30 | 1.69 | 0.04 |
| 2013 | 0.15 | 1.33 | -3.10 | 0.07 | -11.32 | 0.41 | -1.50 |
| 2014 | 0.60 | -0.00 | -2.68 | 0.20 | -8.59 | -0.62 | -1.94 |
| 2015 | 0.92 | 0.63 | -1.90 | 1.04 | -6.44 | -0.43 | -1.54 |
| 2016 | 1.39 | 1.78 | -0.73 | 2.59 | -3.79 | 2.00 | 0.67 |
| 2017 | 1.03 | 1.13 | -2.50 | 1.81 | -7.50 | 0.49 | -1.15 |
| 2018 | 0.24 | 1.54 | -1.71 | 1.08 | -7.67 | 0.11 | -1.34 |
| 2019 | 0.32 | -0.27 | -2.95 | -0.37 | -7.96 | 0.60 | -0.81 |
| 2020 | 0.50 | 1.74 | 0.99 | 0.27 | -2.20 | 1.12 | 0.69 |
| 2021 | 0.64 | 0.36 | -0.99 | 0.61 | -3.79 | 0.48 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.87

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.58% against 3.51%).
- Against the market: long side 1.77% a year (Sharpe 0.83), short side 1.74% (Sharpe 0.86; positive = its names lagged the market); long share 50%. Raw: long 9.64%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.19% | 0.81 | 0.33 |
| mid | 35% | 1.24% | 0.82 | 0.34 |
| high | 31% | 1.08% | 0.63 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.034% | -1.0% | 1340 |
| SUPN@2012-05-01 | SUPN | 0.033% | 1.0% | 1509 |
| MBI@2004-01-02 | MBI | -0.032% | -0.9% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.032% | -0.9% | 249 |
| BZH@2004-01-02 | BZH | 0.032% | 0.9% | 2160 |
| NAV@2004-01-02 | NAV | 0.031% | 0.9% | 2234 |
| INSM@2004-01-02 | INSM | 0.031% | 0.9% | 1908 |
| MGNX@2013-10-10 | MGNX | 0.030% | 0.8% | 1385 |
| CSTM@2013-05-23 | CSTM | 0.029% | 0.8% | 1443 |
| TRGP@2010-12-07 | TRGP | -0.029% | -0.8% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00164 | 130.4% | 0.2138% | 0.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00196 | 103.9% | -0.2033% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00146 | 119.6% | 0.1743% | 0.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00176 | 96.0% | -0.1686% | -0.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00253 | -58.4% | -0.1479% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00128 | 112.4% | -0.1434% | -0.4% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.00357 | -39.4% | 0.1404% | 0.4% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00254 | 53.7% | 0.1367% | 0.4% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00436 | 30.3% | 0.1324% | 0.4% |  |
| 2019-05-09 | SAIL@2017-11-17 | SAIL | 0.00445 | -29.6% | -0.1316% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.90% against 1.84%).
- Against the market: long side 0.69% a year (Sharpe 0.42), short side 1.15% (Sharpe 0.70; positive = its names lagged the market); long share 38%. Raw: long 8.58%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.73% | 1.38 | 0.32 |
| mid | 10% | 0.19% | 0.14 | 0.34 |
| high | -4% | -0.08% | -0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.048% | -2.6% | 2039 |
| GES@2004-01-02 | GES | 0.042% | 2.3% | 2517 |
| MBI@2004-01-02 | MBI | -0.038% | -2.1% | 2517 |
| BAS@2005-12-09 | BAS | -0.036% | -1.9% | 1255 |
| Z@2011-07-20 | Z | -0.032% | -1.7% | 2192 |
| PAAS@2004-01-02 | PAAS | 0.029% | 1.6% | 2517 |
| KOP@2006-02-01 | KOP | 0.028% | 1.5% | 2501 |
| HNI@2004-01-02 | HNI | 0.028% | 1.5% | 2517 |
| IGT@2004-01-02 | IGT | 0.027% | 1.5% | 2517 |
| ITRI@2004-01-02 | ITRI | 0.025% | 1.4% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2206% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2114% | -1.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00174 | 108.0% | 0.1884% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1558% | -0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00168 | 92.6% | 0.1554% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1435% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00138 | 99.8% | 0.1379% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1290% | 0.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00157 | 73.9% | 0.1161% | 0.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00132 | 87.7% | -0.1157% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.27 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **87,775**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
