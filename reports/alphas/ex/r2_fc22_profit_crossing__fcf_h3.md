# r2_fc22_profit_crossing__fcf_h3

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 3 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.23 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.21 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 51% / 28% |
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0881 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.94 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 2.6% |
| cost-model cost a year | 2.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.89 | 0.77 |
| residual Sharpe after momentum and reversal | 1.23 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.22 |
| rank IC x 100 | 0.92 | 0.92 |
| IC t-stat | 1.55 | 1.20 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.11 |
| Sharpe, gross, best-net half-life | 1.23 | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.94 | 0.96 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.23 | **1.23** | 0.03 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.89 | 0.90 | 0.01 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.02 | 0.01 | -0.02 | 0.01 | 0.10 | 0.05 | 0.04 | 0.06 | -0.03 | -0.05 | -0.03 | -0.03 | 0.06 | 0.02 | 0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.89 | 0.24% | 0.34% | 2.7% |
| 2 | 0.70 | 1.03 | 0.68% | 0.32% | 2.5% |
| 5 | 0.94 | 1.23 | 1.12% | 0.33% | 2.6% |
| 10 | 0.68 | 0.93 | 1.07% | 0.36% | 2.8% |
| 20 | 0.85 | 1.09 | 1.84% | 0.41% | 3.3% |
| 40 | 0.36 | 0.58 | 0.91% | 0.38% | 3.0% |
| 60 | 0.28 | 0.50 | 0.74% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.35 | -0.54 | -1.18 | 0.02 | -0.38 | -0.28 | 0.19 | -1.98 | -1.38 | -0.85 | 0.88 | 0.06 | -1.17 | -0.03 | -0.45 | -0.65 | -1.35 | -0.15 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.21 | 1.63 | 1.16 | 1.11 | -0.36 | 1.63 | 1.16 |
| 2013 | -2.25 | 2.02 | 1.85 | 1.00 | 0.46 | 2.02 | 1.85 |
| 2014 | -1.88 | 0.71 | 0.23 | 0.16 | -0.59 | 0.71 | 0.23 |
| 2015 | 1.24 | 1.69 | 1.40 | 1.97 | 1.61 | 1.69 | 1.40 |
| 2016 | -1.87 | 1.49 | 1.14 | 1.77 | 0.45 | 1.49 | 1.14 |
| 2017 | 4.76 | 3.43 | 3.04 | 2.20 | 1.26 | 3.43 | 3.04 |
| 2018 | -0.32 | 0.25 | -0.09 | 1.56 | 1.19 | 0.25 | -0.09 |
| 2019 | 2.13 | 1.69 | 1.42 | 0.19 | -0.22 | 1.69 | 1.42 |
| 2020 | 2.07 | 0.07 | -0.13 | 0.57 | 0.25 | 0.07 | -0.13 |
| 2021 | -0.68 | 1.91 | 1.59 | 0.79 | 0.26 | 1.91 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.23

- Top 1% of name-days: 78% of the gross P&L (51% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.44% against 1.48%).
- Against the market: long side 0.86% a year (Sharpe 0.90), short side 0.62% (Sharpe 0.55; positive = its names lagged the market); long share 58%. Raw: long 1.83%, short -0.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.02% | 1.07 | 0.05 |
| mid | 22% | 0.33% | 0.43 | 0.04 |
| high | 9% | 0.14% | 0.22 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.098% | 6.6% | 267 |
| CATS@2017-04-26 | OTRK | 0.091% | 6.1% | 37 |
| X@2004-01-02 | X | -0.085% | -5.8% | 312 |
| ANR@2005-02-15 | ANR | 0.082% | 5.5% | 56 |
| ANDE@2004-01-02 | ANDE | 0.064% | 4.3% | 312 |
| SSP@2004-01-02 | SSP | 0.063% | 4.2% | 267 |
| FOXF@2013-08-08 | FOXF | -0.061% | -4.1% | 121 |
| NLS@2004-01-02 | NLS | 0.059% | 4.0% | 147 |
| OREX@2007-04-26 | OREX | 0.056% | 3.7% | 57 |
| UPWK@2018-10-03 | UPWK | 0.052% | 3.5% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01346 | -44.5% | 0.5990% | 4.0% |  |
| 2015-03-09 | RTI@2004-01-02 | RTI | 0.01483 | 39.3% | 0.5827% | 3.9% |  |
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01745 | 32.0% | 0.5576% | 3.8% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01747 | -19.6% | -0.3427% | -2.3% |  |
| 2020-05-12 | UPWK@2018-10-03 | UPWK | 0.02003 | 16.9% | 0.3393% | 2.3% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01904 | 16.8% | 0.3207% | 2.2% |  |
| 2020-05-13 | VECO@2004-01-02 | VECO | 0.01959 | -16.3% | -0.3187% | -2.1% |  |
| 2020-08-17 | OSTK@2004-01-02 | OSTK | 0.01178 | 26.5% | 0.3126% | 2.1% |  |
| 2020-08-10 | FLGT@2016-09-29 | FLGT | -0.01436 | 21.3% | -0.3066% | -2.1% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01220 | 23.5% | -0.2868% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 71% of the gross P&L (56% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 0.58% against 0.59%).
- Against the market: long side 0.39% a year (Sharpe 0.71), short side 0.20% (Sharpe 0.37; positive = its names lagged the market); long share 66%. Raw: long -0.16%, short 0.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.46% | 0.86 | 0.01 |
| mid | 33% | 0.19% | 0.58 | 0.01 |
| high | -12% | -0.07% | -0.22 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OREX@2007-04-26 | OREX | 0.074% | 12.6% | 7 |
| UPWK@2018-10-03 | UPWK | 0.047% | 8.1% | 13 |
| NVAX@2004-01-02 | NVAX | -0.041% | -6.9% | 26 |
| CORE@2005-12-02 | CORE | 0.039% | 6.7% | 51 |
| FNB@2004-01-02 | FNB | 0.039% | 6.7% | 51 |
| PHC@2004-01-02 | RNST | 0.039% | 6.7% | 51 |
| GTS@2007-12-07 | GTS | 0.039% | 6.7% | 45 |
| REGI@2012-01-19 | REGI | 0.037% | 6.2% | 46 |
| X@2004-01-02 | X | -0.035% | -6.0% | 51 |
| BLDR@2005-06-22 | BLDR | 0.035% | 5.9% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01745 | 32.0% | 0.5576% | 9.5% |  |
| 2020-05-12 | UPWK@2018-10-03 | UPWK | 0.02039 | 16.9% | 0.3453% | 5.9% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01904 | 16.8% | 0.3207% | 5.5% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01601 | -19.6% | -0.3141% | -5.4% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01220 | 23.5% | -0.2868% | -4.9% |  |
| 2020-08-12 | NVAX@2004-01-02 | NVAX | 0.01629 | -16.8% | -0.2732% | -4.7% |  |
| 2020-08-10 | FLGT@2016-09-29 | FLGT | -0.01222 | 21.3% | -0.2609% | -4.5% |  |
| 2019-05-14 | ARNA@2004-01-02 | ARNA | 0.01732 | 12.8% | 0.2215% | 3.8% |  |
| 2021-08-11 | MWK@2019-06-12 | ATER | -0.01304 | -16.9% | 0.2201% | 3.8% |  |
| 2020-05-12 | DK@2006-05-04 | DK | -0.01913 | -11.3% | 0.2169% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 1.14 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **68,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
