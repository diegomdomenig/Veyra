# r2_ps14_liq_matched_horizon_rev__slowturn_z10

-Z_10 to t-1 only in the third with the lowest turnover.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.48 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.60 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 17% / -23% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.60% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.48 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.40 | 0.33 |
| residual Sharpe after momentum and reversal | 0.48 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.51 |
| rank IC x 100 | -0.07 | -0.04 |
| IC t-stat | -0.90 | -0.49 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.91 |
| Sharpe, gross, best-net half-life | 0.50 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.49 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.58 | **0.48** | -0.22 | 0.30 | 0.36 |
| unsmoothed (h0) | 0.40 | -0.28 | -0.03 | 0.55 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.28 | -0.07 | -0.14 | 0.08 | 0.10 | -0.50 | -0.29 | -0.22 | -0.29 | 0.26 | 0.34 | 0.25 | 0.28 | -0.14 | 0.49 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | 0.40 | -4.91% | 5.74% | 45.5% |
| 2 | -0.84 | 0.39 | -2.12% | 2.85% | 22.6% |
| 5 | -0.43 | 0.51 | -1.06% | 2.05% | 16.3% |
| 10 | -0.14 | 0.58 | -0.36% | 1.55% | 12.3% |
| 20 | -0.04 | 0.50 | -0.11% | 1.14% | 9.0% |
| 40 | -0.10 | 0.30 | -0.28% | 0.84% | 6.7% |
| 60 | -0.17 | 0.17 | -0.49% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.03 | -0.02 | -0.03 | 0.02 | 0.02 | 0.01 | 0.04 | 0.08 | 0.06 | 0.09 | -0.02 | -0.04 | -0.03 | -0.01 | 0.06 | 0.01 | 0.02 | -0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.20 | -0.70 | -0.51 | -4.00 | 0.47 | -0.18 |
| 2013 | -0.17 | 0.06 | -1.17 | -0.04 | -4.23 | 0.29 | -0.58 |
| 2014 | -0.22 | -0.01 | -0.96 | -0.62 | -3.81 | -0.01 | -0.73 |
| 2015 | -0.13 | -0.62 | -1.45 | 0.22 | -3.19 | -0.82 | -1.39 |
| 2016 | 0.04 | 2.11 | 1.12 | -0.08 | -3.09 | 2.51 | 1.74 |
| 2017 | 0.25 | 1.04 | 0.05 | 1.03 | -2.54 | 0.72 | -0.00 |
| 2018 | 0.08 | 0.06 | -0.88 | 0.53 | -2.83 | -0.13 | -0.79 |
| 2019 | 0.03 | 1.50 | 0.60 | 0.49 | -2.91 | 1.28 | 0.65 |
| 2020 | 0.03 | 0.55 | 0.18 | 1.44 | 0.40 | 0.26 | -0.03 |
| 2021 | -0.29 | 1.32 | 0.66 | 0.03 | -1.99 | 1.20 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.58

- Top 1% of name-days: 94% of the gross P&L (17% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.47% against 1.44%).
- Against the market: long side 0.69% a year (Sharpe 0.30), short side 0.75% (Sharpe 0.25; positive = its names lagged the market); long share 48%. Raw: long 8.57%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.98% | 0.54 | 0.56 |
| mid | -4% | -0.05% | -0.06 | 0.22 |
| high | 35% | 0.51% | 0.66 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PPC@2009-12-29 | PPC | -0.080% | -5.6% | 2493 |
| ANGI@2011-11-17 | ANGI | -0.060% | -4.1% | 1910 |
| EDMC@2009-10-02 | EDMC | -0.058% | -4.0% | 147 |
| ASF@2004-01-02 | NSP | -0.050% | -3.5% | 2517 |
| SNHY@2004-01-02 | HLIO | 0.047% | 3.3% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.044% | -3.1% | 1196 |
| MMYT@2010-08-12 | MMYT | 0.043% | 3.0% | 1258 |
| WPRT@2008-08-15 | WPRT | -0.042% | -2.9% | 121 |
| SDRL@2010-04-15 | SDRL | -0.041% | -2.8% | 144 |
| NVGS@2013-11-21 | NVGS | -0.041% | -2.8% | 902 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00247 | 109.7% | 0.2710% | 1.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00354 | 74.1% | -0.2623% | -1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00315 | -82.8% | 0.2607% | 1.8% | yes |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00415 | 52.1% | 0.2165% | 1.5% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00353 | 57.8% | -0.2044% | -1.4% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00200 | -91.8% | -0.1840% | -1.3% | yes |
| 2019-12-16 | WVE@2015-11-11 | WVE | -0.00321 | -55.3% | 0.1779% | 1.2% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | -0.00276 | 62.4% | -0.1724% | -1.2% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00405 | 41.2% | -0.1667% | -1.2% |  |
| 2013-05-07 | DCO@2004-01-02 | DCO | -0.00576 | -27.1% | 0.1561% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.14% against 1.08%).
- Against the market: long side 0.17% a year (Sharpe 0.07), short side 0.91% (Sharpe 0.27; positive = its names lagged the market); long share 16%. Raw: long 8.05%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.57% | 0.32 | 0.58 |
| mid | 3% | 0.03% | 0.03 | 0.21 |
| high | 45% | 0.49% | 0.60 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PPC@2009-12-29 | PPC | -0.069% | -6.4% | 2043 |
| HOLI@2008-08-01 | HOLI | 0.065% | 6.0% | 2390 |
| EROS@2013-11-13 | EROS | -0.063% | -5.8% | 875 |
| CVI@2007-10-23 | CVI | -0.055% | -5.0% | 1091 |
| CSTM@2013-05-23 | CSTM | 0.053% | 4.9% | 1345 |
| USM@2004-01-02 | USM | 0.052% | 4.8% | 2517 |
| MSA@2004-01-02 | MSA | 0.049% | 4.5% | 2485 |
| MMYT@2010-08-12 | MMYT | 0.045% | 4.1% | 1142 |
| LBTYK@2005-09-07 | LBTYK | 0.045% | 4.1% | 1188 |
| DISH@2004-01-02 | DISH | -0.042% | -3.9% | 1712 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00529 | 71.6% | -0.3787% | -3.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00232 | 109.7% | 0.2544% | 2.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00275 | 84.2% | -0.2316% | -2.1% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00342 | 62.9% | -0.2154% | -2.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00301 | 71.5% | 0.2149% | 2.0% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00313 | -62.2% | -0.1945% | -1.8% |  |
| 2020-03-10 | TNK@2007-12-13 | TNK | -0.00542 | 35.6% | -0.1930% | -1.8% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.00469 | 35.8% | -0.1679% | -1.6% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.00401 | -41.3% | -0.1657% | -1.5% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00394 | 41.8% | 0.1645% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **10,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
