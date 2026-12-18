# r2_ps18_lowvol_move_rev__1530_slow_mirror

Mirror at 15:30, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.07 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.27 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 11.4% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.38% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.00 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.10 | 0.86 |
| residual Sharpe after momentum and reversal | 1.07 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.00 |
| rank IC x 100 | 0.26 | 0.28 |
| IC t-stat | 3.65 | 3.22 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.68 |
| Sharpe, gross, best-net half-life | 0.67 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.11 |
| best-net half-life | 40 | 40 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.27 | **1.07** | -0.00 | 0.53 | 0.62 |
| unsmoothed (h0) | 1.10 | 0.78 | 0.01 | 0.40 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | -0.10 | -0.13 | 0.10 | 0.14 | -0.54 | -0.44 | -0.19 | -0.26 | 0.27 | 0.33 | 0.25 | 0.25 | -0.15 | 0.60 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.13 | 1.10 | -7.71% | 10.18% | 80.8% |
| 2 | -1.15 | 1.27 | -2.89% | 5.84% | 46.3% |
| 5 | -0.59 | 1.15 | -1.44% | 3.99% | 31.7% |
| 10 | -0.27 | 1.06 | -0.64% | 2.88% | 22.8% |
| 20 | -0.09 | 0.91 | -0.21% | 2.03% | 16.1% |
| 40 | -0.06 | 0.67 | -0.15% | 1.43% | 11.4% |
| 60 | -0.10 | 0.52 | -0.22% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.13 | 0.04 | 0.01 | -0.03 | -0.01 | 0.01 | -0.04 | -0.07 | -0.02 | 0.05 | 0.07 | 0.03 | -0.03 | 0.05 | 0.03 | 0.08 | -0.02 | -0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.39 | -2.15 | 2.32 | -5.65 | 2.38 | 1.26 |
| 2013 | 0.12 | 2.48 | -2.94 | 1.37 | -8.07 | 1.37 | 0.09 |
| 2014 | 0.36 | 1.13 | -2.75 | 1.06 | -5.94 | 0.76 | -0.44 |
| 2015 | 0.28 | 1.81 | -2.47 | 1.70 | -5.99 | -0.71 | -1.56 |
| 2016 | 0.23 | 0.55 | -2.91 | 0.79 | -5.12 | 1.42 | 0.25 |
| 2017 | 0.38 | 1.27 | -3.12 | 1.54 | -6.11 | -0.09 | -1.20 |
| 2018 | 0.19 | 1.02 | -2.46 | 0.77 | -5.61 | -0.32 | -1.19 |
| 2019 | 0.23 | 1.55 | -2.39 | 1.09 | -5.79 | 2.10 | 1.18 |
| 2020 | 0.58 | 2.41 | 1.40 | 2.36 | 0.62 | 0.71 | 0.38 |
| 2021 | -0.14 | -0.04 | -2.36 | -0.87 | -5.21 | 0.63 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.27

- Top 1% of name-days: 55% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 3.20% against 3.20%).
- Against the market: long side 1.96% a year (Sharpe 0.69), short side 1.24% (Sharpe 0.35; positive = its names lagged the market); long share 61%. Raw: long 9.84%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.26% | 1.04 | 0.40 |
| mid | 29% | 0.93% | 0.84 | 0.28 |
| high | 31% | 1.01% | 0.91 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASBC@2004-01-02 | ASB | 0.054% | 1.7% | 2517 |
| CVI@2007-10-23 | CVI | -0.048% | -1.5% | 2013 |
| USM@2004-01-02 | USM | 0.042% | 1.3% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.040% | -1.3% | 1269 |
| SBCF@2004-01-02 | SBCF | 0.040% | 1.2% | 1132 |
| FULT@2004-01-02 | FULT | 0.039% | 1.2% | 2517 |
| TDS@2004-01-02 | TDS | 0.038% | 1.2% | 2517 |
| GBCI@2004-01-02 | GBCI | -0.037% | -1.1% | 2517 |
| COKE@2004-01-02 | COKE | -0.036% | -1.1% | 1234 |
| MSA@2004-01-02 | MSA | 0.036% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00327 | 71.5% | 0.2336% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00232 | 92.6% | 0.2145% | 0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00391 | 47.2% | -0.1845% | -0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00244 | 62.9% | -0.1534% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00345 | 42.1% | -0.1453% | -0.5% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00356 | -37.9% | 0.1350% | 0.4% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00259 | 51.2% | -0.1326% | -0.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00389 | 33.8% | -0.1314% | -0.4% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00498 | -25.8% | -0.1283% | -0.4% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00369 | 33.0% | 0.1220% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.10

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.70% against 2.72%).
- Against the market: long side 1.54% a year (Sharpe 0.53), short side 1.18% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 9.42%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.83% | 1.47 | 0.40 |
| mid | 15% | 0.41% | 0.36 | 0.28 |
| high | 17% | 0.48% | 0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HNI@2004-01-02 | HNI | 0.050% | 1.8% | 1865 |
| PFG@2004-01-02 | PFG | 0.046% | 1.7% | 2283 |
| ROP@2004-01-02 | ROP | 0.044% | 1.6% | 2478 |
| MORN@2005-05-03 | MORN | -0.044% | -1.6% | 2517 |
| OTTR@2004-01-02 | OTTR | 0.043% | 1.6% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.042% | -1.6% | 555 |
| TDS@2004-01-02 | TDS | 0.042% | 1.5% | 730 |
| JJSF@2004-01-02 | JJSF | 0.042% | 1.5% | 2197 |
| ROLL@2005-08-10 | ROLL | 0.039% | 1.4% | 2206 |
| TCB@2004-01-02 |  | 0.038% | 1.4% | 1519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00359 | 92.6% | 0.3326% | 1.2% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00385 | 47.2% | -0.1817% | -0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00200 | 71.5% | 0.1426% | 0.5% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00363 | -37.9% | 0.1374% | 0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00347 | -38.6% | 0.1341% | 0.5% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00342 | -38.7% | -0.1324% | -0.5% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00367 | -35.0% | -0.1286% | -0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00360 | 33.8% | -0.1217% | -0.4% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00307 | 38.8% | 0.1189% | 0.4% |  |
| 2018-03-23 | GSM@2009-07-30 | GSM | 0.00495 | -23.7% | -0.1172% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.22 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **20,596**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
