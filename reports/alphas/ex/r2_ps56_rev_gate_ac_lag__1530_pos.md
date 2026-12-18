# r2_ps56_rev_gate_ac_lag__1530_pos

__1530, the follow side only (rho_1 > 0).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -976% / 18% / 166% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.63 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -2.02 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 17.5% |
| cost-model cost a year | 7.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.09% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.11 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | 0.11 |
| residual Sharpe after momentum and reversal | 0.26 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.06 |
| rank IC x 100 | -0.17 | -0.17 |
| IC t-stat | -1.63 | -1.27 |
| P&L t-stat, gross, unsmoothed | -0.46 | 0.36 |
| Sharpe, gross, best-net half-life | 0.08 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **0.26** | 0.49 | -0.39 | 0.59 |
| unsmoothed (h0) | -0.15 | 0.12 | -0.02 | -0.23 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.31 | -0.04 | 0.11 | -0.06 | -0.19 | 0.57 | 0.42 | 0.23 | 0.30 | -0.26 | -0.31 | -0.19 | -0.22 | 0.15 | 0.61 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.75 | -0.15 | -15.28% | 14.62% | 116.0% |
| 2 | -3.95 | -0.72 | -13.03% | 10.42% | 82.7% |
| 5 | -3.02 | -0.79 | -10.04% | 7.19% | 57.0% |
| 10 | -2.33 | -0.67 | -7.65% | 5.18% | 41.1% |
| 20 | -1.58 | -0.39 | -5.25% | 3.68% | 29.2% |
| 40 | -0.93 | -0.09 | -3.18% | 2.64% | 20.9% |
| 60 | -0.62 | 0.08 | -2.18% | 2.21% | 17.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | 0.00 | -0.03 | -0.02 | 0.13 | 0.00 | 0.05 | -0.02 | 0.13 | 0.18 | 0.06 | -0.13 | -0.01 | -0.03 | 0.17 | 0.09 | -0.02 | -0.04 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -0.33 | -1.35 | 0.48 | -9.40 | -0.33 | -1.35 |
| 2013 | 0.13 | 0.99 | -0.15 | 1.36 | -10.40 | 0.99 | -0.15 |
| 2014 | -0.35 | 1.38 | 0.69 | 0.64 | -7.74 | 1.38 | 0.69 |
| 2015 | -0.60 | 1.55 | 0.87 | -0.19 | -7.57 | 1.55 | 0.87 |
| 2016 | -0.77 | -1.34 | -2.36 | -2.49 | -9.78 | -1.34 | -2.36 |
| 2017 | -0.37 | 0.25 | -0.80 | -1.11 | -10.64 | 0.25 | -0.80 |
| 2018 | -0.13 | 0.96 | -0.03 | -1.08 | -10.06 | 0.96 | -0.03 |
| 2019 | 0.28 | -1.39 | -2.23 | 1.63 | -6.19 | -1.39 | -2.23 |
| 2020 | -0.17 | -0.15 | -0.50 | 0.02 | -2.47 | -0.15 | -0.50 |
| 2021 | -0.18 | -0.93 | -1.69 | -0.58 | -5.23 | -0.93 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -976% of the gross P&L (18% of the absolute contributions); top 10 names: 166%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.23% against 0.27%).
- Against the market: long side 0.36% a year (Sharpe 0.18), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 132%. Raw: long 8.23%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | -0.27% | -0.18 | 0.33 |
| mid | 261% | 0.72% | 0.42 | 0.34 |
| high | -62% | -0.17% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.260% | 94.9% | 2014 |
| ALLK@2018-07-19 | ALLK | -0.163% | -59.6% | 610 |
| ADXS@2013-10-17 | ADXS | 0.076% | 27.9% | 653 |
| GPAC@2015-10-29 | PRPL | 0.060% | 21.9% | 442 |
| SM@2004-01-02 | SM | 0.058% | 21.2% | 2307 |
| APPY@2007-08-28 | RIOT | 0.056% | 20.5% | 439 |
| TERP@2014-07-18 |  | 0.056% | 20.3% | 1281 |
| WPRT@2008-08-15 | WPRT | 0.053% | 19.2% | 733 |
| OMI@2004-01-02 | OMI | -0.051% | -18.8% | 2367 |
| FTSV@2018-06-28 |  | 0.051% | 18.7% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00824 | 281.1% | 2.3167% | 84.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.01532 | 110.5% | -1.6934% | -61.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01033 | 61.6% | 0.6362% | 23.3% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01174 | 41.2% | -0.4836% | -17.7% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | 0.01341 | -33.8% | -0.4528% | -16.6% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00630 | 61.9% | 0.3898% | 14.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00352 | 109.7% | -0.3860% | -14.1% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.01223 | 30.8% | 0.3762% | 13.8% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01482 | 23.1% | 0.3424% | 12.5% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.01006 | 27.9% | -0.2804% | -10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -70% of the gross P&L (14% of the absolute contributions); top 10 names: -99%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.59% against -0.41%).
- Against the market: long side -0.21% a year (Sharpe -0.15), short side -0.20% (Sharpe -0.13; positive = its names lagged the market); long share 51%. Raw: long 7.68%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | -0.48% | -0.44 | 0.32 |
| mid | -33% | 0.13% | 0.11 | 0.34 |
| high | 16% | -0.07% | -0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.066% | -16.2% | 1383 |
| PETD@2004-01-02 | PDCE | 0.052% | -12.7% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.039% | -9.6% | 2013 |
| Z@2011-07-20 | Z | 0.037% | -9.1% | 2391 |
| OVAS@2013-04-30 | OVAS | 0.037% | -9.1% | 463 |
| PENN@2004-01-02 | PENN | 0.037% | -9.0% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.037% | -8.9% | 1153 |
| MBI@2004-01-02 | MBI | 0.033% | -8.2% | 2517 |
| ERI@2014-09-22 | CZR | 0.033% | -8.1% | 1177 |
| CVNA@2017-04-28 | CVNA | 0.033% | -8.0% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00118 | 281.1% | 0.3329% | -8.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00124 | 230.9% | 0.2860% | -7.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00159 | 134.8% | 0.2148% | -5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00110 | 168.1% | 0.1855% | -4.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00121 | 140.1% | 0.1689% | -4.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00122 | 119.6% | -0.1461% | 3.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00131 | 110.5% | -0.1447% | 3.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00167 | -81.2% | -0.1359% | 3.3% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1337% | -3.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00145 | 87.0% | -0.1260% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.03 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **66,523**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
