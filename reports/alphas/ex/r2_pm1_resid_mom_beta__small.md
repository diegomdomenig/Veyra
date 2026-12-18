# r2_pm1_resid_mom_beta__small

Main, only the less liquid half of the universe.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 15% / 36% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.12 |
| residual Sharpe after momentum and reversal | 0.09 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.20 |
| rank IC x 100 | 0.43 | 0.57 |
| IC t-stat | 3.71 | 3.93 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.38 |
| Sharpe, gross, best-net half-life | 0.37 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.80 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.09** | 0.76 | -0.02 | 0.81 |
| unsmoothed (h0) | 0.31 | -0.12 | 0.84 | -0.00 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.15 | -0.02 | 0.01 | -0.01 | 0.87 | 0.01 | 0.39 | 0.10 | -0.31 | -0.38 | -0.23 | -0.32 | 0.25 | 0.80 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.31 | -0.37% | 1.37% | 10.9% |
| 2 | 0.08 | 0.31 | 0.34% | 0.68% | 5.4% |
| 5 | 0.14 | 0.33 | 0.56% | 0.52% | 4.1% |
| 10 | 0.16 | 0.33 | 0.62% | 0.43% | 3.4% |
| 20 | 0.16 | 0.32 | 0.61% | 0.37% | 3.0% |
| 40 | 0.18 | 0.33 | 0.67% | 0.34% | 2.7% |
| 60 | 0.22 | 0.37 | 0.82% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.43 | 0.43 | 0.41 | 0.42 | 0.43 | 0.43 | 0.42 | 0.43 | 0.43 | 0.42 | 0.43 | 0.40 | 0.38 | 0.38 | 0.39 | 0.40 | 0.38 | 0.37 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.22 | 0.01 | -0.05 | -0.62 | 0.22 | 0.01 |
| 2013 | 0.26 | 1.19 | 0.98 | 0.59 | 0.01 | 1.19 | 0.98 |
| 2014 | 0.26 | 0.30 | 0.07 | 0.67 | 0.07 | 0.30 | 0.07 |
| 2015 | 1.31 | 1.47 | 1.36 | 1.63 | 1.33 | 1.47 | 1.36 |
| 2016 | 0.00 | -1.67 | -1.82 | -1.47 | -1.93 | -1.67 | -1.82 |
| 2017 | 0.65 | 0.63 | 0.44 | 0.74 | 0.26 | 0.63 | 0.44 |
| 2018 | 0.62 | 0.64 | 0.47 | 0.94 | 0.50 | 0.64 | 0.47 |
| 2019 | -0.04 | -0.35 | -0.50 | -0.79 | -1.20 | -0.35 | -0.50 |
| 2020 | 0.33 | 0.12 | 0.00 | -0.26 | -0.51 | 0.12 | 0.00 |
| 2021 | 0.72 | 1.59 | 1.43 | 1.44 | 0.98 | 1.59 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -44% of the gross P&L (15% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.34% against 1.40%).
- Against the market: long side 0.94% a year (Sharpe 0.39), short side 0.46% (Sharpe 0.18; positive = its names lagged the market); long share 67%. Raw: long 8.81%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.71% | 0.30 | 0.63 |
| mid | 43% | 0.60% | 0.32 | 0.36 |
| high | 6% | 0.08% | 0.42 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.077% | 5.5% | 694 |
| OMI@2004-01-02 | OMI | 0.068% | 4.9% | 2366 |
| SCST@2004-01-02 | SAIA | 0.064% | 4.6% | 2517 |
| BCEI@2011-12-15 |  | 0.063% | 4.5% | 1588 |
| FLGT@2016-09-29 | FLGT | 0.063% | 4.5% | 441 |
| TROX@2012-06-18 | TROX | 0.055% | 3.9% | 1655 |
| STRP@2013-08-01 |  | 0.054% | 3.9% | 564 |
| SGRY@2015-10-01 | SGRY | 0.054% | 3.9% | 463 |
| PDC@2004-01-05 | PES | -0.052% | -3.8% | 816 |
| UCTT@2004-03-25 | UCTT | 0.051% | 3.7% | 1195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00410 | -81.2% | -0.3332% | -2.4% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00225 | 145.0% | 0.3256% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00132 | 230.9% | -0.3049% | -2.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00367 | 75.0% | -0.2754% | -2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00256 | 101.1% | 0.2591% | 1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00357 | 70.5% | 0.2520% | 1.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00317 | -78.8% | -0.2501% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00242 | 87.7% | -0.2122% | -1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00208 | 95.9% | 0.1999% | 1.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00230 | 85.2% | -0.1962% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -110% of the gross P&L (13% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.24% against 1.26%).
- Against the market: long side 0.76% a year (Sharpe 0.32), short side 0.50% (Sharpe 0.17; positive = its names lagged the market); long share 61%. Raw: long 8.63%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.59% | 0.23 | 0.65 |
| mid | 53% | 0.66% | 0.34 | 0.35 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCST@2004-01-02 | SAIA | 0.067% | 5.3% | 2393 |
| TROX@2012-06-18 | TROX | 0.067% | 5.3% | 1487 |
| MAXR@2017-10-10 | MAXR | 0.062% | 4.9% | 524 |
| UCTT@2004-03-25 | UCTT | 0.058% | 4.6% | 1090 |
| BCEI@2011-12-15 |  | 0.055% | 4.4% | 1112 |
| PTLA@2013-05-22 | PTLA | -0.054% | -4.3% | 660 |
| MED@2004-01-02 | MED | 0.054% | 4.3% | 2059 |
| FIZ@2004-01-02 | FIZZ | 0.052% | 4.1% | 1231 |
| OYOG@2004-01-02 | GEOS | 0.051% | 4.1% | 1298 |
| OMI@2004-01-02 | OMI | 0.051% | 4.1% | 2144 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00185 | 230.9% | -0.4279% | -3.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00294 | 130.0% | -0.3817% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00262 | 145.0% | 0.3803% | 3.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00388 | -81.2% | -0.3153% | -2.5% | yes |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00372 | 69.6% | 0.2593% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00311 | 83.0% | -0.2583% | -2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00268 | 87.3% | 0.2336% | 1.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00295 | 75.0% | -0.2212% | -1.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00218 | 95.1% | -0.2069% | -1.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00262 | 76.3% | 0.2001% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.52 | -2.19 |

## Trials

Trials in this window, every evaluation counted: **8,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
