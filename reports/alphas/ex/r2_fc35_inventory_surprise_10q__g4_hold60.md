# r2_fc35_inventory_surprise_10q__g4_hold60

__g4 held flat 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 4.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 5.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.62 |
| residual Sharpe after momentum and reversal | 0.52 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.68 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 4.95 | 4.92 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.83 |
| Sharpe, gross, best-net half-life | 0.46 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.19 |
| best-net half-life | 5 | 0 |
| style R² | 0.35 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.52** | 0.30 | -0.01 | 0.32 |
| unsmoothed (h0) | 0.63 | 0.52 | 0.30 | -0.01 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.00 | -0.01 | 0.01 | -0.07 | 0.50 | 0.01 | 0.04 | 0.20 | -0.19 | -0.16 | -0.04 | -0.04 | 0.21 | 0.35 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.63 | 0.27% | 0.96% | 7.7% |
| 2 | 0.14 | 0.52 | 0.33% | 0.66% | 5.2% |
| 5 | 0.14 | 0.46 | 0.33% | 0.51% | 4.0% |
| 10 | 0.13 | 0.41 | 0.32% | 0.42% | 3.3% |
| 20 | 0.13 | 0.39 | 0.32% | 0.36% | 2.9% |
| 40 | 0.13 | 0.38 | 0.32% | 0.32% | 2.6% |
| 60 | 0.13 | 0.37 | 0.31% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.30 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 | 0.26 | 0.27 | 0.25 | 0.25 | 0.25 | 0.23 | 0.24 | 0.23 | 0.22 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.75 | 1.07 | 1.75 | 1.07 | 1.41 | 1.00 |
| 2013 | 0.13 | 0.17 | -0.67 | 0.17 | -0.67 | 0.11 | -0.42 |
| 2014 | 0.47 | 1.47 | 0.70 | 1.47 | 0.70 | 1.51 | 1.04 |
| 2015 | 0.61 | 1.69 | 1.04 | 1.69 | 1.04 | 1.35 | 0.94 |
| 2016 | 0.12 | -0.68 | -1.26 | -0.68 | -1.26 | -0.95 | -1.33 |
| 2017 | 0.60 | 1.80 | 1.09 | 1.80 | 1.09 | 1.43 | 0.98 |
| 2018 | 0.31 | 1.61 | 1.01 | 1.61 | 1.01 | 1.00 | 0.64 |
| 2019 | 0.05 | 0.07 | -0.47 | 0.07 | -0.47 | 0.04 | -0.29 |
| 2020 | -0.06 | -0.93 | -1.22 | -0.93 | -1.22 | -0.83 | -1.02 |
| 2021 | 0.55 | 1.95 | 1.49 | 1.95 | 1.49 | 1.67 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -73% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.63% against 1.49%).
- Against the market: long side 1.76% a year (Sharpe 0.81), short side -0.28% (Sharpe -0.14; positive = its names lagged the market); long share 119%. Raw: long 9.63%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.17% | 0.13 | 0.37 |
| mid | 52% | 0.78% | 0.64 | 0.32 |
| high | 36% | 0.54% | 0.49 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.136% | -9.1% | 2087 |
| UCTT@2004-03-25 | UCTT | 0.090% | 6.1% | 1066 |
| SOLR@2008-07-24 |  | 0.088% | 5.9% | 270 |
| SPWRA@2008-09-30 | SPWR | 0.086% | 5.8% | 2049 |
| NVCR@2015-10-02 | NVCR | 0.084% | 5.6% | 624 |
| TSLA@2010-06-29 | TSLA | 0.083% | 5.6% | 2233 |
| PLCE@2004-01-02 | PLCE | -0.082% | -5.5% | 2258 |
| MTW@2004-01-02 | MTW | -0.073% | -4.9% | 2100 |
| TLRY@2018-07-19 | TLRY | 0.073% | 4.9% | 437 |
| CWH@2016-10-07 | CWH | 0.072% | 4.8% | 874 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00546 | 103.9% | -0.5676% | -3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00263 | 134.8% | -0.3551% | -2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00374 | -92.8% | 0.3465% | 2.3% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00270 | 114.4% | -0.3085% | -2.1% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00487 | 55.5% | -0.2702% | -1.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00428 | 58.7% | 0.2512% | 1.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00396 | -60.0% | 0.2379% | 1.6% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00550 | -42.8% | 0.2356% | 1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00277 | 84.2% | -0.2335% | -1.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00334 | 67.9% | -0.2265% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.44 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **86,487**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
