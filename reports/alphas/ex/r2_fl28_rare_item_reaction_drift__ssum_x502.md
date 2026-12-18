# r2_fl28_rare_item_reaction_drift__ssum_x502

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's summed item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; bare 5.02 filings left out; held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 21% / 22% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.72 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.65 |
| residual Sharpe after momentum and reversal | 0.83 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.60 |
| rank IC x 100 | 0.22 | 0.11 |
| IC t-stat | 2.38 | 1.30 |
| P&L t-stat, gross, unsmoothed | 2.31 | 1.99 |
| Sharpe, gross, best-net half-life | 0.26 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.83** | 0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.83 | 0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.03 | 0.01 | -0.04 | -0.06 | 0.07 | 0.04 | 0.02 | 0.03 | -0.02 | 0.00 | -0.04 | -0.02 | 0.03 | 0.02 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 0.75 | -2.56% | 3.43% | 27.3% |
| 2 | -1.55 | 0.44 | -2.15% | 2.51% | 19.9% |
| 5 | -1.49 | 0.25 | -1.87% | 1.93% | 15.3% |
| 10 | -1.18 | 0.26 | -1.36% | 1.41% | 11.2% |
| 20 | -0.81 | 0.32 | -0.89% | 0.99% | 7.8% |
| 40 | -0.57 | 0.30 | -0.63% | 0.71% | 5.7% |
| 60 | -0.50 | 0.26 | -0.57% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.03 | -0.01 | -0.03 | 0.01 | -0.05 | -0.06 | 0.00 | -0.07 | -0.06 | -0.11 | -0.03 | -0.08 | -0.08 | -0.03 | -0.01 | 0.08 | 0.10 | 0.15 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.15 | -2.74 | 0.15 | -2.74 | -0.77 | -1.65 |
| 2013 | 0.28 | 0.25 | -3.11 | 0.25 | -3.11 | -0.02 | -0.98 |
| 2014 | 0.51 | 2.14 | -0.91 | 2.14 | -0.91 | 1.12 | 0.28 |
| 2015 | -0.39 | -1.60 | -4.27 | -1.60 | -4.27 | 0.30 | -0.50 |
| 2016 | 0.33 | 1.49 | -1.22 | 1.49 | -1.22 | 0.07 | -0.70 |
| 2017 | 0.06 | 0.29 | -2.39 | 0.29 | -2.39 | 0.89 | 0.00 |
| 2018 | 0.24 | 1.78 | -0.72 | 1.78 | -0.72 | 0.28 | -0.50 |
| 2019 | 0.49 | -0.06 | -2.67 | -0.06 | -2.67 | -2.20 | -3.00 |
| 2020 | 0.46 | 0.94 | -0.73 | 0.94 | -0.73 | 1.15 | 0.60 |
| 2021 | 0.09 | 1.90 | -0.20 | 1.90 | -0.20 | 1.05 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 82% of the gross P&L (21% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.01% against 1.12%).
- Against the market: long side 0.31% a year (Sharpe 0.24), short side 0.82% (Sharpe 0.62; positive = its names lagged the market); long share 27%. Raw: long 8.14%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.30% | 0.31 | 0.30 |
| mid | 55% | 0.62% | 0.62 | 0.32 |
| high | 18% | 0.20% | 0.23 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.133% | 11.8% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.097% | 8.6% | 1742 |
| AMC@2013-12-18 | AMC | 0.060% | 5.4% | 1491 |
| ADS@2004-01-02 | ADS | -0.059% | -5.2% | 2517 |
| AAOI@2013-09-26 | AAOI | 0.056% | 5.0% | 1553 |
| IHP@2004-01-02 | DIN | 0.054% | 4.8% | 2517 |
| NBR@2004-01-02 | NBR | -0.053% | -4.7% | 2078 |
| CWEI@2004-01-02 |  | 0.052% | 4.6% | 1340 |
| OCN@2004-01-02 | OCN | -0.045% | -4.0% | 1125 |
| RUTH@2005-08-09 | RUTH | -0.044% | -3.9% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 230.9% | 0.3856% | 3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00215 | 172.2% | -0.3700% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00275 | 130.4% | 0.3591% | 3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00249 | 134.8% | 0.3362% | 3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00296 | 92.7% | 0.2743% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00245 | 103.9% | -0.2549% | -2.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00302 | 81.4% | -0.2455% | -2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00243 | 96.0% | 0.2334% | 2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00274 | -81.2% | 0.2221% | 2.0% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00248 | 87.7% | -0.2175% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.26 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **24,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
