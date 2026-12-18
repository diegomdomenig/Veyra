# r2_fc22_profit_crossing__fcf_dn_h20

Down-crossings only: cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 20 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.30 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.28 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 41% / 14% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0154 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.67 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.85 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 4.4% |
| cost-model cost a year | 3.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 1.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.31 | 1.06 |
| residual Sharpe after momentum and reversal | 1.30 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.04 |
| rank IC x 100 | -0.26 | 0.02 |
| IC t-stat | -0.72 | 0.06 |
| P&L t-stat, gross, unsmoothed | 3.67 | 3.12 |
| Sharpe, gross, best-net half-life | 1.31 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 | 0.70 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.31 | **1.30** | 0.02 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.31 | 1.30 | 0.02 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | -0.03 | -0.01 | 0.02 | -0.03 | 0.07 | 0.02 | 0.03 | 0.08 | 0.03 | -0.05 | 0.03 | -0.02 | 0.00 | 0.02 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.85 | 1.31 | 1.11% | 0.55% | 4.4% |
| 2 | 0.57 | 0.96 | 0.83% | 0.49% | 3.9% |
| 5 | 0.41 | 0.77 | 0.67% | 0.49% | 3.9% |
| 10 | 0.37 | 0.72 | 0.69% | 0.52% | 4.1% |
| 20 | 0.38 | 0.69 | 0.85% | 0.52% | 4.2% |
| 40 | 0.03 | 0.32 | 0.07% | 0.36% | 2.9% |
| 60 | -0.04 | 0.26 | -0.08% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.29 | -0.26 | -0.29 | -0.37 | -0.46 | -0.40 | -0.38 | -0.52 | -0.63 | -0.60 | -0.54 | -0.70 | -0.72 | -0.47 | -0.38 | -0.37 | -0.38 | -0.44 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.35 | 1.43 | 0.69 | 1.43 | 0.69 | 1.43 | 0.69 |
| 2013 | 0.76 | 1.87 | 1.18 | 1.87 | 1.18 | 1.87 | 1.18 |
| 2014 | -1.35 | 1.28 | 0.59 | 1.28 | 0.59 | 1.28 | 0.59 |
| 2015 | 0.18 | 0.23 | -0.14 | 0.23 | -0.14 | 0.23 | -0.14 |
| 2016 | 1.99 | 0.72 | 0.29 | 0.72 | 0.29 | 0.72 | 0.29 |
| 2017 | -0.69 | 2.94 | 2.43 | 2.94 | 2.43 | 2.94 | 2.43 |
| 2018 | 0.99 | 1.80 | 1.33 | 1.80 | 1.33 | 1.80 | 1.33 |
| 2019 | -1.40 | 2.61 | 2.19 | 2.61 | 2.19 | 2.61 | 2.19 |
| 2020 | -0.64 | -0.76 | -0.99 | -0.76 | -0.99 | -0.76 | -0.99 |
| 2021 | -1.23 | 2.03 | 1.70 | 2.03 | 1.70 | 2.03 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.31

- Top 1% of name-days: 61% of the gross P&L (41% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 1.65% against 1.72%).
- Against the market: long side 0.38% a year (Sharpe 0.48), short side 1.33% (Sharpe 0.86; positive = its names lagged the market); long share 22%. Raw: long 1.28%, short 0.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.71% | 0.79 | 0.09 |
| mid | 30% | 0.51% | 0.55 | 0.07 |
| high | 29% | 0.49% | 0.73 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPI@2011-12-15 | LPI | -0.075% | -4.4% | 385 |
| NLS@2004-01-02 | NLS | 0.072% | 4.2% | 262 |
| CATS@2017-04-26 | OTRK | 0.066% | 3.9% | 49 |
| GRPN@2011-11-04 | GRPN | 0.066% | 3.8% | 170 |
| ANR@2005-02-15 | ANR | 0.061% | 3.5% | 126 |
| RRD@2004-03-01 | RRD | 0.054% | 3.2% | 412 |
| CDE@2004-01-02 | CDE | 0.054% | 3.1% | 395 |
| MDCO@2004-01-02 | MDCO | -0.053% | -3.1% | 456 |
| MWK@2019-06-12 | ATER | -0.052% | -3.0% | 34 |
| EBS@2006-11-15 | EBS | 0.051% | 3.0% | 540 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.01471 | -37.9% | 0.5570% | 3.3% |  |
| 2016-05-26 | ISIS@2004-01-02 | IONS | -0.01413 | -39.4% | 0.5570% | 3.3% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01019 | 47.2% | -0.4813% | -2.8% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01072 | -44.5% | 0.4771% | 2.8% |  |
| 2015-08-31 | MDCO@2004-01-02 | MDCO | -0.01678 | 21.9% | -0.3672% | -2.1% |  |
| 2020-05-18 | EB@2018-09-20 | EB | -0.01397 | 24.6% | -0.3433% | -2.0% |  |
| 2018-11-12 | CNCE@2014-02-13 | CNCE | -0.01499 | -21.6% | 0.3239% | 1.9% |  |
| 2020-05-18 | DK@2006-05-04 | DK | -0.01307 | 21.5% | -0.2812% | -1.6% |  |
| 2020-08-27 | FLGT@2016-09-29 | FLGT | -0.00996 | -28.1% | 0.2798% | 1.6% |  |
| 2017-11-21 | CYTK@2004-04-29 | CYTK | -0.01085 | -25.7% | 0.2785% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.17 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **69,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
