# r2_lc59_flow_twin_rev__d1530

Minus today's close(t-1)->15:30 residual move vs the twins' same move.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.40 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.07 |
| IC t-stat (Newey-West, 10 lags) | 4.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -2.60 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 29.2% |
| cost-model cost a year | 10.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / 1.45% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.10 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 0.99 |
| residual Sharpe after momentum and reversal | 1.05 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.20 |
| rank IC x 100 | 0.61 | 0.59 |
| IC t-stat | 4.47 | 4.22 |
| P&L t-stat, gross, unsmoothed | 3.05 | 2.70 |
| Sharpe, gross, best-net half-life | 1.04 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.30 | **1.05** | 0.00 | 0.59 | 0.50 |
| unsmoothed (h0) | 1.17 | 0.92 | 0.01 | 0.25 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.36 | -0.00 | -0.08 | 0.08 | 0.24 | -0.30 | -0.67 | -0.00 | -0.33 | 0.14 | 0.24 | 0.14 | 0.18 | -0.01 | 0.65 | -1.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.99 | 1.17 | -14.34% | 16.88% | 134.0% |
| 2 | -2.01 | 1.30 | -6.26% | 10.07% | 79.9% |
| 5 | -0.92 | 1.29 | -2.97% | 6.89% | 54.7% |
| 10 | -0.47 | 1.23 | -1.47% | 5.05% | 40.1% |
| 20 | -0.28 | 1.04 | -0.83% | 3.67% | 29.2% |
| 40 | -0.32 | 0.68 | -0.94% | 2.71% | 21.5% |
| 60 | -0.35 | 0.50 | -1.05% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | -0.03 | -0.05 | -0.02 | -0.14 | -0.12 | 0.03 | 0.05 | -0.03 | 0.00 | -0.13 | 0.09 | 0.07 | 0.03 | -0.06 | 0.00 | 0.04 | 0.05 | -0.11 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 2.30 | -4.57 | 0.09 | -12.33 | 3.01 | 0.88 |
| 2013 | 0.57 | 1.77 | -5.72 | 1.16 | -11.85 | 1.73 | -0.74 |
| 2014 | 0.66 | 1.21 | -4.64 | 1.52 | -10.31 | 0.39 | -1.82 |
| 2015 | 0.86 | 1.57 | -4.49 | 1.83 | -9.53 | -0.13 | -2.11 |
| 2016 | 1.38 | 3.21 | -2.09 | 4.04 | -5.56 | 1.99 | 0.09 |
| 2017 | 0.80 | 2.62 | -4.72 | 2.94 | -10.73 | 0.55 | -1.80 |
| 2018 | 0.18 | 2.44 | -3.50 | 1.03 | -10.27 | 0.38 | -1.43 |
| 2019 | 0.57 | -0.03 | -5.58 | 0.95 | -9.93 | 0.74 | -1.14 |
| 2020 | 0.96 | 1.65 | 0.29 | 1.16 | -1.96 | 1.54 | 0.95 |
| 2021 | 0.22 | 0.76 | -1.91 | 0.28 | -5.46 | 1.19 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.30

- Top 1% of name-days: 40% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 4.18% against 4.06%).
- Against the market: long side 2.20% a year (Sharpe 1.23), short side 1.86% (Sharpe 1.15; positive = its names lagged the market); long share 54%. Raw: long 10.08%, short -6.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.64% | 1.33 | 0.33 |
| mid | 34% | 1.38% | 1.05 | 0.34 |
| high | 26% | 1.04% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRA@2009-12-17 | KRA | -0.037% | -0.9% | 2517 |
| MBI@2004-01-02 | MBI | -0.036% | -0.9% | 2517 |
| LCI@2004-01-02 | LCI | 0.035% | 0.9% | 1504 |
| ASPS@2009-08-10 | ASPS | -0.033% | -0.8% | 2175 |
| SGMS@2004-01-02 | SGMS | -0.032% | -0.8% | 2517 |
| OSG@2004-01-02 | OSG | -0.031% | -0.8% | 210 |
| CD@2004-01-02 | CAR | -0.030% | -0.7% | 2517 |
| GME@2004-01-02 | GME | -0.030% | -0.7% | 2249 |
| SEDG@2015-03-26 | SEDG | 0.030% | 0.7% | 1368 |
| UIS@2004-01-02 | UIS | -0.029% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00124 | 145.0% | 0.1804% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00138 | 130.0% | -0.1793% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1722% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00235 | 67.9% | -0.1593% | -0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00165 | 89.7% | -0.1482% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1445% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1439% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00149 | 95.2% | -0.1416% | -0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00147 | 96.0% | -0.1413% | -0.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00135 | 103.9% | -0.1406% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.95% against 2.79%).
- Against the market: long side 1.25% a year (Sharpe 0.90), short side 1.54% (Sharpe 1.18; positive = its names lagged the market); long share 45%. Raw: long 9.14%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.67% | 1.53 | 0.33 |
| mid | 27% | 0.74% | 0.68 | 0.34 |
| high | 14% | 0.38% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.037% | 1.3% | 2517 |
| TMSTw@2014-06-19 | TMST | 0.032% | 1.1% | 1136 |
| ASPS@2009-08-10 | ASPS | -0.031% | -1.1% | 2171 |
| SEDG@2015-03-26 | SEDG | 0.031% | 1.1% | 1368 |
| Z@2011-07-20 | Z | -0.030% | -1.1% | 2292 |
| ITRI@2004-01-02 | ITRI | 0.028% | 1.0% | 2517 |
| MBI@2004-01-02 | MBI | -0.028% | -1.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.027% | 1.0% | 1106 |
| VRX@2004-01-02 | BHC | -0.025% | -0.9% | 2349 |
| METH@2004-01-09 | MEI | 0.025% | 0.9% | 2040 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.1993% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1975% | -0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00142 | 101.1% | -0.1441% | -0.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00204 | 65.2% | -0.1328% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00102 | 124.5% | 0.1264% | 0.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00133 | 92.4% | -0.1231% | -0.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00138 | 87.7% | -0.1215% | -0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00126 | 96.0% | -0.1206% | -0.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00140 | -81.2% | 0.1140% | 0.4% | yes |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00123 | 89.7% | -0.1106% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.43 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **8,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
