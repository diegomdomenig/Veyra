# r2_xs18_ea_drift_news_silence__xern_covered

Complement of __xern_silent: releases with coverage beyond the earnings note, no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 17% / 15% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.21 |
| residual Sharpe after momentum and reversal | 0.32 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.42 |
| rank IC x 100 | 0.28 | 0.33 |
| IC t-stat | 4.21 | 4.26 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.65 |
| Sharpe, gross, best-net half-life | 0.55 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.32** | 0.50 | 0.06 | 0.56 |
| unsmoothed (h0) | 0.21 | -0.11 | 0.49 | 0.05 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.20 | 0.05 | -0.07 | 0.07 | 0.67 | -0.10 | 0.48 | 0.09 | -0.43 | -0.39 | -0.26 | -0.30 | 0.50 | 0.69 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.21 | -1.73% | 2.19% | 17.4% |
| 2 | -0.25 | 0.26 | -0.81% | 1.42% | 11.3% |
| 5 | -0.07 | 0.32 | -0.23% | 1.00% | 7.9% |
| 10 | 0.10 | 0.41 | 0.31% | 0.70% | 5.5% |
| 20 | 0.25 | 0.50 | 0.77% | 0.50% | 4.0% |
| 40 | 0.33 | 0.54 | 1.01% | 0.39% | 3.1% |
| 60 | 0.35 | 0.55 | 1.08% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.28 | 0.30 | 0.31 | 0.29 | 0.31 | 0.28 | 0.27 | 0.27 | 0.24 | 0.25 | 0.26 | 0.24 | 0.23 | 0.21 | 0.22 | 0.20 | 0.21 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.61 | 0.33 | 1.84 | 0.79 | 0.61 | 0.33 |
| 2013 | -0.16 | -1.22 | -1.63 | -2.06 | -3.28 | -1.22 | -1.63 |
| 2014 | 0.34 | 0.91 | 0.51 | 0.35 | -0.95 | 0.91 | 0.51 |
| 2015 | 0.48 | 2.14 | 1.90 | 1.07 | 0.29 | 2.14 | 1.90 |
| 2016 | 0.14 | -0.83 | -1.04 | -1.60 | -2.42 | -0.83 | -1.04 |
| 2017 | 0.62 | 1.63 | 1.40 | 2.46 | 1.51 | 1.63 | 1.40 |
| 2018 | 0.25 | 1.38 | 1.15 | 0.46 | -0.59 | 1.38 | 1.15 |
| 2019 | 0.21 | -0.31 | -0.52 | -0.11 | -0.91 | -0.31 | -0.52 |
| 2020 | 0.22 | 0.87 | 0.75 | 0.09 | -0.31 | 0.87 | 0.75 |
| 2021 | 0.64 | 0.30 | 0.14 | -0.00 | -0.61 | 0.30 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -58% of the gross P&L (17% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.88% against 1.67%).
- Against the market: long side 1.83% a year (Sharpe 0.70), short side -0.16% (Sharpe -0.12; positive = its names lagged the market); long share 110%. Raw: long 9.70%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.28% | 0.32 | 0.22 |
| mid | 62% | 1.04% | 0.76 | 0.33 |
| high | 21% | 0.35% | 0.19 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.172% | -10.2% | 2257 |
| NVAX@2004-01-02 | NVAX | -0.086% | -5.1% | 908 |
| VEEV@2013-10-16 | VEEV | 0.074% | 4.4% | 1784 |
| FTNT@2009-11-18 | FTNT | 0.070% | 4.2% | 2372 |
| EPAM@2012-02-08 | EPAM | 0.065% | 3.9% | 1979 |
| HUBS@2014-10-09 | HUBS | 0.062% | 3.7% | 1547 |
| SQ@2015-11-19 | SQ | 0.059% | 3.6% | 1172 |
| DXCM@2005-04-14 | DXCM | 0.059% | 3.5% | 2430 |
| ANET@2014-06-06 | ANET | 0.059% | 3.5% | 1476 |
| COUP@2016-10-06 | COUP | 0.057% | 3.4% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00382 | 134.8% | -0.5145% | -3.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00383 | 92.7% | -0.3552% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00306 | 103.9% | -0.3181% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2890% | -1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00267 | 98.0% | 0.2617% | 1.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00378 | 67.9% | -0.2565% | -1.5% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00379 | -61.1% | -0.2319% | -1.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00372 | -60.0% | 0.2233% | 1.3% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00318 | 68.7% | 0.2184% | 1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00246 | 87.7% | -0.2162% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -108% of the gross P&L (18% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.88% against 0.71%).
- Against the market: long side 1.40% a year (Sharpe 0.47), short side -0.71% (Sharpe -0.31; positive = its names lagged the market); long share 201%. Raw: long 9.29%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.38% | 0.32 | 0.21 |
| mid | 23% | 0.16% | 0.10 | 0.32 |
| high | 23% | 0.17% | 0.08 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.274% | -38.5% | 1215 |
| DBRN@2004-01-02 | ASNA | -0.138% | -19.4% | 506 |
| ADBE@2004-01-02 | ADBE | 0.101% | 14.3% | 1528 |
| ZS@2018-03-16 | ZS | -0.097% | -13.6% | 379 |
| JCP@2004-01-02 | JCP | 0.092% | 13.0% | 754 |
| QSC@2004-01-02 |  | 0.091% | 12.8% | 184 |
| RHAT@2004-01-02 |  | 0.089% | 12.5% | 1141 |
| KMRT@2004-01-02 | SHLD | 0.087% | 12.3% | 680 |
| ULTA@2007-10-25 | ULTA | 0.085% | 12.0% | 1454 |
| ORCL@2004-01-02 | ORCL | -0.085% | -11.9% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00927 | 72.5% | -0.6726% | -9.5% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02300 | 27.8% | -0.6390% | -9.0% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01105 | 57.4% | -0.6345% | -8.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00629 | 98.0% | 0.6168% | 8.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01126 | 51.1% | -0.5754% | -8.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00421 | 134.8% | -0.5671% | -8.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00605 | 92.7% | -0.5609% | -7.9% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00827 | 52.1% | -0.4314% | -6.1% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.03399 | 12.2% | 0.4161% | 5.9% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02410 | 16.2% | -0.3911% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.34 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **28,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
