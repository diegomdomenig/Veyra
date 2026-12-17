# r2_lc59_flow_twin_rev__w1

Minus own 1-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.06** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.84 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.11 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 13% / -0% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.24 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 21.9% |
| cost-model cost a year | 8.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.71% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.90 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.52 |
| residual Sharpe after momentum and reversal | 0.84 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.94 |
| rank IC x 100 | -0.02 | -0.04 |
| IC t-stat | -0.24 | -0.38 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.61 |
| Sharpe, gross, best-net half-life | 0.61 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.61 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.06 | **0.84** | -0.06 | 0.67 | 0.66 |
| unsmoothed (h0) | 0.72 | 0.29 | 0.01 | 0.38 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.32 | -0.02 | -0.08 | 0.06 | 0.21 | -0.54 | -0.44 | -0.11 | -0.33 | 0.19 | 0.27 | 0.17 | 0.10 | -0.09 | 0.61 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.25 | 0.72 | -15.64% | 16.94% | 134.4% |
| 2 | -2.58 | 0.98 | -7.53% | 10.15% | 80.6% |
| 5 | -1.27 | 1.06 | -3.92% | 6.95% | 55.2% |
| 10 | -0.71 | 1.06 | -2.14% | 5.10% | 40.5% |
| 20 | -0.40 | 0.93 | -1.18% | 3.72% | 29.5% |
| 40 | -0.37 | 0.61 | -1.14% | 2.76% | 21.9% |
| 60 | -0.39 | 0.44 | -1.23% | 2.35% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | 0.02 | -0.13 | -0.11 | 0.06 | 0.06 | 0.02 | -0.02 | -0.14 | 0.13 | 0.08 | 0.05 | -0.07 | 0.01 | 0.07 | 0.07 | -0.09 | -0.11 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 2.85 | -1.70 | 3.63 | -9.41 | 2.86 | 1.49 |
| 2013 | -0.04 | 1.60 | -3.83 | 0.77 | -15.70 | 1.02 | -0.68 |
| 2014 | -0.33 | 0.85 | -3.12 | -0.25 | -14.09 | 0.08 | -1.49 |
| 2015 | 0.05 | 0.60 | -3.74 | 0.42 | -12.21 | -0.81 | -2.07 |
| 2016 | -0.33 | 0.55 | -3.46 | 0.11 | -11.62 | 0.84 | -0.50 |
| 2017 | 0.36 | 0.55 | -4.30 | 1.30 | -12.82 | -0.17 | -1.63 |
| 2018 | 0.50 | 2.23 | -2.06 | 3.15 | -10.19 | -0.13 | -1.25 |
| 2019 | -0.61 | -0.53 | -4.56 | -1.21 | -13.67 | 0.77 | -0.40 |
| 2020 | -0.09 | 1.65 | 0.72 | 0.95 | -2.37 | 0.98 | 0.51 |
| 2021 | -0.35 | 1.83 | -0.35 | 0.25 | -6.81 | 0.75 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.06

- Top 1% of name-days: 81% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 3.31% against 3.28%).
- Against the market: long side 1.73% a year (Sharpe 0.97), short side 1.56% (Sharpe 1.00; positive = its names lagged the market); long share 53%. Raw: long 9.57%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.55% | 0.46 | 0.34 |
| mid | 47% | 1.53% | 1.25 | 0.33 |
| high | 37% | 1.20% | 0.91 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASF@2004-01-02 | NSP | -0.031% | -1.0% | 2506 |
| TGI@2004-01-02 | TGI | 0.031% | 0.9% | 2517 |
| BZH@2004-01-02 | BZH | 0.031% | 0.9% | 2292 |
| KRA@2009-12-17 | KRA | -0.030% | -0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.030% | -0.9% | 901 |
| CVNA@2017-04-28 | CVNA | 0.029% | 0.9% | 843 |
| LCI@2004-01-02 | LCI | 0.029% | 0.9% | 1537 |
| UNFI@2004-01-02 | UNFI | -0.029% | -0.9% | 2517 |
| WVE@2015-11-11 | WVE | 0.029% | 0.9% | 580 |
| OSG@2004-01-02 | OSG | -0.029% | -0.9% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00585 | -46.8% | -0.2737% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00173 | 130.4% | 0.2261% | 0.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00359 | 61.9% | -0.2224% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00182 | 112.4% | -0.2042% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00123 | 145.0% | 0.1783% | 0.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00231 | 76.3% | 0.1764% | 0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00201 | 84.4% | 0.1699% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1658% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1612% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00170 | 95.1% | -0.1611% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.51% against 1.55%).
- Against the market: long side 0.84% a year (Sharpe 0.64), short side 0.72% (Sharpe 0.63; positive = its names lagged the market); long share 54%. Raw: long 8.69%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.51% | 0.52 | 0.34 |
| mid | 35% | 0.54% | 0.52 | 0.33 |
| high | 32% | 0.50% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -3.5% | 2249 |
| LCI@2004-01-02 | LCI | 0.041% | 2.7% | 1517 |
| ALNY@2004-05-28 | ALNY | -0.033% | -2.1% | 2013 |
| CSTM@2013-05-23 | CSTM | 0.030% | 2.0% | 1587 |
| CVNA@2017-04-28 | CVNA | 0.030% | 1.9% | 843 |
| CODX@2017-07-12 | CODX | 0.029% | 1.9% | 423 |
| ASPS@2009-08-10 | ASPS | -0.028% | -1.8% | 2166 |
| AXK@2004-01-02 | AXDX | -0.028% | -1.8% | 1283 |
| W@2014-10-02 | W | -0.028% | -1.8% | 1494 |
| EXAS@2004-01-02 | EXAS | -0.027% | -1.8% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00109 | 193.5% | 0.2099% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1790% | -1.2% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00094 | 188.8% | 0.1770% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1623% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1379% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1296% | -0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00122 | -87.3% | -0.1069% | -0.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00076 | 134.8% | -0.1019% | -0.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00111 | 91.1% | -0.1014% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00083 | 120.1% | -0.0995% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.09 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
