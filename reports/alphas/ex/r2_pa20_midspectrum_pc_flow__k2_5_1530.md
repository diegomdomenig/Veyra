# r2_pa20_midspectrum_pc_flow__k2_5_1530

Continuation of PCs 2-5 with the partial day as the newer of 2 days.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 12.0% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 1.50% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.74 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.74 |
| residual Sharpe after momentum and reversal | 0.76 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.72 |
| rank IC x 100 | 0.25 | 0.30 |
| IC t-stat | 1.31 | 1.19 |
| P&L t-stat, gross, unsmoothed | 1.99 | 2.41 |
| Sharpe, gross, best-net half-life | 0.66 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.76** | 0.50 | -0.23 | 0.35 |
| unsmoothed (h0) | 0.60 | 0.76 | -0.06 | -0.17 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.25 | 0.03 | 0.08 | -0.01 | 0.01 | 0.47 | 0.19 | 0.33 | 0.13 | -0.32 | -0.36 | -0.30 | -0.28 | 0.24 | 0.41 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.42 | 0.60 | -9.86% | 12.05% | 95.6% |
| 2 | -1.37 | 0.44 | -5.67% | 7.26% | 57.6% |
| 5 | -0.81 | 0.43 | -3.33% | 4.86% | 38.6% |
| 10 | -0.47 | 0.44 | -1.90% | 3.45% | 27.4% |
| 20 | -0.23 | 0.45 | -0.92% | 2.46% | 19.5% |
| 40 | 0.07 | 0.58 | 0.28% | 1.79% | 14.2% |
| 60 | 0.23 | 0.66 | 0.94% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.15 | -0.28 | -0.07 | 0.04 | 0.00 | 0.12 | -0.11 | 0.04 | 0.25 | 0.21 | -0.01 | -0.08 | 0.07 | 0.35 | 0.05 | 0.07 | -0.24 | -0.43 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.16 | -0.58 | 0.39 | -3.99 | 0.16 | -0.58 |
| 2013 | 0.05 | 1.06 | 0.45 | -0.16 | -5.42 | 1.06 | 0.45 |
| 2014 | -0.21 | 2.36 | 1.85 | 0.70 | -3.03 | 2.36 | 1.85 |
| 2015 | -0.33 | 1.75 | 1.47 | -0.33 | -3.17 | 1.75 | 1.47 |
| 2016 | -0.57 | -0.61 | -1.25 | 0.05 | -3.00 | -0.61 | -1.25 |
| 2017 | 0.85 | 0.29 | -0.18 | 1.29 | -2.36 | 0.29 | -0.18 |
| 2018 | 1.21 | 0.75 | 0.20 | 1.61 | -1.83 | 0.75 | 0.20 |
| 2019 | 0.91 | -0.36 | -0.83 | 1.69 | -1.30 | -0.36 | -0.83 |
| 2020 | 0.06 | 1.08 | 0.87 | 0.58 | -1.34 | 1.08 | 0.87 |
| 2021 | 0.23 | -0.32 | -0.87 | 0.52 | -1.94 | -0.32 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 44% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.59% against 2.71%).
- Against the market: long side 1.19% a year (Sharpe 0.50), short side 1.50% (Sharpe 0.64; positive = its names lagged the market); long share 44%. Raw: long 9.07%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.18% | -0.11 | 0.34 |
| mid | 52% | 1.42% | 0.80 | 0.34 |
| high | 54% | 1.47% | 0.88 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCw@2015-06-19 | CC | -0.159% | -5.9% | 1383 |
| STRP@2013-08-01 |  | 0.095% | 3.5% | 563 |
| AMC@2013-12-18 | AMC | 0.067% | 2.5% | 1484 |
| SHOP@2015-05-21 | SHOP | 0.051% | 1.9% | 1404 |
| AG@2010-12-15 | AG | 0.050% | 1.9% | 2242 |
| ACAM@2019-05-09 | LOTZ | 0.050% | 1.9% | 16 |
| ARWR@2004-09-03 | ARWR | 0.045% | 1.6% | 1422 |
| ROKU@2017-09-28 | ROKU | 0.043% | 1.6% | 816 |
| IAG@2004-01-02 | IAG | 0.043% | 1.6% | 750 |
| DVAX@2004-02-19 | DVAX | -0.041% | -1.5% | 996 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-07-08 | CCw@2015-06-19 | CC | -0.02634 | 17.1% | -0.4496% | -1.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00856 | 43.1% | -0.3685% | -1.4% |  |
| 2021-05-13 | KOSS@2004-01-02 | KOSS | 0.03023 | 11.8% | 0.3574% | 1.3% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | 0.01528 | -19.5% | -0.2975% | -1.1% |  |
| 2014-02-07 | RXII@2008-03-12 | GALE | 0.01870 | 15.5% | 0.2891% | 1.1% |  |
| 2018-11-05 | ALTR@2017-11-01 | ALTR | -0.01483 | -19.0% | 0.2817% | 1.0% |  |
| 2018-10-10 | ROKU@2017-09-28 | ROKU | -0.02112 | -12.5% | 0.2636% | 1.0% |  |
| 2021-05-11 | ACAM@2019-05-09 | LOTZ | -0.01720 | -14.4% | 0.2483% | 0.9% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | -0.00628 | -39.4% | 0.2473% | 0.9% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00916 | 26.4% | 0.2420% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.45% against 2.44%).
- Against the market: long side 1.22% a year (Sharpe 0.57), short side 1.22% (Sharpe 0.56; positive = its names lagged the market); long share 50%. Raw: long 9.10%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.10% | -0.06 | 0.34 |
| mid | 57% | 1.40% | 0.79 | 0.34 |
| high | 47% | 1.14% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOV@2004-01-02 | MOV | 0.043% | 1.8% | 2517 |
| PCG@2004-01-02 | PCG | -0.043% | -1.8% | 2517 |
| STRP@2013-08-01 |  | 0.041% | 1.7% | 563 |
| RAD@2004-01-02 | RAD | 0.039% | 1.6% | 1442 |
| TLRY@2018-07-19 | TLRY | 0.036% | 1.5% | 582 |
| ITCI@2014-01-31 | ITCI | 0.033% | 1.4% | 1593 |
| CVNA@2017-04-28 | CVNA | 0.033% | 1.3% | 900 |
| RSC@2004-01-02 | REX | -0.033% | -1.3% | 1613 |
| ICPT@2012-10-11 | ICPT | 0.032% | 1.3% | 2008 |
| SSW@2005-08-09 | ATCO | 0.032% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00187 | 145.0% | -0.2718% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00258 | 87.7% | -0.2265% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1920% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1910% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00113 | 168.1% | 0.1897% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1645% | 0.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00195 | 70.5% | -0.1377% | -0.6% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00239 | 56.7% | 0.1356% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1321% | 0.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00227 | 55.9% | -0.1271% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.27 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **37,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
