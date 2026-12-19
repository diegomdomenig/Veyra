# r2_fc35_inventory_surprise_10q__g4inv_h60

-G4(inventory) alone (rows of the G4 form); SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 11% / 25% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.70 |
| residual Sharpe after momentum and reversal | 0.84 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.67 |
| rank IC x 100 | -0.01 | 0.05 |
| IC t-stat | -0.13 | 0.65 |
| P&L t-stat, gross, unsmoothed | 1.76 | 2.16 |
| Sharpe, gross, best-net half-life | 0.42 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.20 |
| best-net half-life | 2 | 2 |
| style R² | 0.40 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.84** | -0.17 | -0.06 | 0.13 |
| unsmoothed (h0) | 0.57 | 0.84 | -0.17 | -0.06 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.22 | -0.01 | 0.00 | -0.14 | -0.34 | 0.11 | -0.51 | 0.11 | 0.29 | 0.28 | 0.23 | 0.28 | -0.41 | 0.40 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.57 | -0.05% | 1.10% | 8.7% |
| 2 | -0.02 | 0.42 | -0.04% | 0.75% | 6.0% |
| 5 | -0.06 | 0.30 | -0.14% | 0.57% | 4.5% |
| 10 | -0.11 | 0.19 | -0.26% | 0.45% | 3.5% |
| 20 | -0.16 | 0.10 | -0.38% | 0.36% | 2.9% |
| 40 | -0.21 | 0.02 | -0.52% | 0.31% | 2.5% |
| 60 | -0.24 | -0.02 | -0.59% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | -0.09 | -0.10 | -0.09 | -0.11 | -0.09 | -0.09 | -0.11 | -0.09 | -0.11 | -0.10 | -0.08 | -0.10 | -0.10 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.53 | 0.70 | 1.53 | 0.70 | 1.52 | 0.89 |
| 2013 | 0.11 | 1.04 | 0.09 | 1.04 | 0.09 | 0.65 | -0.05 |
| 2014 | 0.35 | 1.32 | 0.49 | 1.32 | 0.49 | 0.84 | 0.23 |
| 2015 | -0.26 | -0.65 | -1.23 | -0.65 | -1.23 | -0.83 | -1.26 |
| 2016 | 0.44 | 2.34 | 1.90 | 2.34 | 1.90 | 2.23 | 1.90 |
| 2017 | -0.26 | -1.28 | -1.98 | -1.28 | -1.98 | -1.56 | -2.08 |
| 2018 | 0.17 | 1.93 | 1.11 | 1.93 | 1.11 | 1.57 | 0.99 |
| 2019 | -0.38 | 0.00 | -0.84 | 0.00 | -0.84 | -0.02 | -0.63 |
| 2020 | -0.40 | -0.48 | -0.89 | -0.48 | -0.89 | -0.55 | -0.87 |
| 2021 | 0.04 | 0.74 | 0.30 | 0.74 | 0.30 | 0.69 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 85% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.15% against 1.31%).
- Against the market: long side 1.47% a year (Sharpe 0.67), short side -0.18% (Sharpe -0.09; positive = its names lagged the market); long share 114%. Raw: long 9.35%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.41% | 0.35 | 0.36 |
| mid | 25% | 0.33% | 0.25 | 0.33 |
| high | 43% | 0.57% | 0.52 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.117% | 9.0% | 2049 |
| PLCE@2004-01-02 | PLCE | -0.093% | -7.1% | 2258 |
| GME@2004-01-02 | GME | 0.093% | 7.1% | 2087 |
| TLRY@2018-07-19 | TLRY | 0.076% | 5.8% | 437 |
| TSLA@2010-06-29 | TSLA | -0.075% | -5.8% | 2233 |
| BLNK@2018-02-14 | BLNK | -0.075% | -5.7% | 138 |
| CIR@2004-01-02 | CIR | 0.073% | 5.6% | 2094 |
| UNFI@2004-01-02 | UNFI | 0.073% | 5.6% | 2300 |
| CWH@2016-10-07 | CWH | 0.070% | 5.4% | 874 |
| REGI@2012-01-19 | REGI | 0.070% | 5.4% | 1497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00320 | 114.4% | -0.3657% | -2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00311 | 103.9% | 0.3229% | 2.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00316 | 92.8% | 0.2931% | 2.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00475 | 58.7% | 0.2785% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00332 | 83.0% | 0.2757% | 2.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00398 | 68.6% | 0.2728% | 2.1% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00521 | 52.1% | 0.2714% | 2.1% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00453 | 55.5% | -0.2511% | -1.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00348 | 71.9% | 0.2500% | 1.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00302 | 75.0% | 0.2262% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.09 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **86,347**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
