# r2_an52_pt_batch_relative__ctrl_raw

Control: the raw dT (not relative) of the main's batch items, DECAY 42 (is relative better than raw on the same names?).

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 31% / -2% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0098 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.43% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 1.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.11 |
| residual Sharpe after momentum and reversal | 0.33 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.31 |
| rank IC x 100 | 0.11 | 0.05 |
| IC t-stat | 1.79 | 0.69 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.32 |
| Sharpe, gross, best-net half-life | 0.43 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.33** | 0.43 | -0.04 | 0.18 |
| unsmoothed (h0) | 0.21 | 0.13 | 0.31 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.07 | 0.05 | -0.04 | -0.03 | 0.41 | 0.03 | 0.20 | 0.10 | -0.19 | -0.21 | -0.19 | -0.13 | 0.16 | 0.20 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.21 | -0.36% | 1.15% | 9.1% |
| 2 | 0.08 | 0.28 | 0.36% | 0.81% | 6.5% |
| 5 | 0.14 | 0.30 | 0.67% | 0.66% | 5.2% |
| 10 | 0.15 | 0.29 | 0.76% | 0.53% | 4.2% |
| 20 | 0.17 | 0.30 | 0.81% | 0.43% | 3.4% |
| 40 | 0.25 | 0.37 | 1.14% | 0.37% | 2.9% |
| 60 | 0.32 | 0.43 | 1.43% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.12 | 0.13 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 | 0.11 | 0.10 | 0.09 | 0.08 | 0.05 | 0.08 | 0.05 | 0.02 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.44 | 0.30 | 0.04 | -0.37 | 0.44 | 0.30 |
| 2013 | 0.10 | -0.06 | -0.25 | -0.83 | -1.22 | -0.06 | -0.25 |
| 2014 | 0.46 | 0.67 | 0.57 | 1.08 | 0.92 | 0.67 | 0.57 |
| 2015 | -0.08 | 0.91 | 0.82 | -0.84 | -0.90 | 0.91 | 0.82 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.07 | 0.71 | 0.60 | -0.10 | -0.37 | 0.71 | 0.60 |
| 2019 | 0.00 | -0.04 | -0.20 | 0.92 | 0.51 | -0.04 | -0.20 |
| 2020 | 0.26 | -0.10 | -0.26 | 1.07 | 0.66 | -0.10 | -0.26 |
| 2021 | 0.08 | 1.16 | 1.00 | -0.40 | -0.85 | 1.16 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 26% of the gross P&L (31% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 2.05% against 1.96%).
- Against the market: long side 0.24% a year (Sharpe 0.04), short side 1.72% (Sharpe 0.28; positive = its names lagged the market); long share 12%. Raw: long 6.50%, short -4.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.03% | 0.01 | 0.07 |
| mid | 68% | 1.33% | 0.43 | 0.18 |
| high | 30% | 0.60% | 0.20 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.546% | -27.9% | 192 |
| BCEI@2011-12-15 |  | 0.340% | 17.4% | 833 |
| SYRG@2011-07-27 | SYRG | 0.306% | 15.7% | 192 |
| BBG@2004-12-10 | BBG | 0.300% | 15.3% | 760 |
| KOG@2006-06-21 |  | 0.272% | 13.9% | 49 |
| NBL@2004-01-02 |  | -0.268% | -13.7% | 1067 |
| LEAP@2005-06-29 |  | -0.245% | -12.5% | 363 |
| SAGE@2014-07-18 | SAGE | 0.237% | 12.1% | 870 |
| RGNX@2015-09-17 | RGNX | -0.220% | -11.2% | 870 |
| CXO@2007-08-03 |  | -0.219% | -11.2% | 1365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.18251 | -18.5% | -3.3804% | -17.3% |  |
| 2014-12-09 | SYRG@2011-07-27 | SYRG | 0.19715 | 14.7% | 2.8986% | 14.8% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.18287 | 14.8% | 2.6994% | 13.8% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12511 | -19.4% | -2.4256% | -12.4% |  |
| 2014-12-16 | SYRG@2011-07-27 | SYRG | 0.20319 | 11.8% | 2.3985% | 12.3% |  |
| 2012-02-08 | AVID@2004-01-02 | AVID | -0.11140 | 19.1% | -2.1320% | -10.9% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.18366 | -11.6% | -2.1269% | -10.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01763 | 112.4% | -1.9818% | -10.1% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.08170 | -24.1% | 1.9660% | 10.1% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.07973 | -23.4% | 1.8665% | 9.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -190% of the gross P&L (23% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.04% against 0.92%).
- Against the market: long side -0.33% a year (Sharpe -0.06), short side 1.22% (Sharpe 0.19; positive = its names lagged the market); long share -37%. Raw: long 4.89%, short -3.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | -1.01% | -0.37 | 0.05 |
| mid | 215% | 1.98% | 0.63 | 0.14 |
| high | -5% | -0.05% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NOG@2008-03-26 | NOG | -0.750% | -81.4% | 51 |
| BBG@2004-12-10 | BBG | 0.684% | 74.2% | 177 |
| LEAP@2005-06-29 | LEAP | -0.647% | -70.3% | 92 |
| OAS@2010-06-17 | OAS | -0.475% | -51.5% | 167 |
| APA@2004-01-02 | APA | -0.465% | -50.4% | 857 |
| REXX@2007-07-25 | REXX | 0.441% | 47.9% | 60 |
| ARO@2004-01-02 | ARO | 0.395% | 42.9% | 74 |
| SAGE@2014-07-18 | SAGE | 0.344% | 37.3% | 345 |
| PDC@2004-01-05 | PES | -0.338% | -36.7% | 97 |
| PETD@2004-01-02 | PDCE | 0.304% | 33.0% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.03495 | 112.4% | -3.9286% | -42.7% |  |
| 2014-11-28 | SYRG@2011-07-27 | SYRG | 0.20761 | -18.5% | -3.8452% | -41.8% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.18430 | 14.8% | 2.7204% | 29.6% |  |
| 2014-12-17 | BBG@2004-12-10 | BBG | 0.13988 | 19.1% | 2.6737% | 29.1% |  |
| 2014-11-28 | NOG@2008-03-26 | NOG | 0.12999 | -19.4% | -2.5203% | -27.4% |  |
| 2014-11-28 | BBG@2004-12-10 | BBG | -0.09469 | -24.1% | 2.2784% | 24.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02490 | 87.0% | 2.1660% | 23.5% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.18533 | -11.6% | -2.1463% | -23.3% |  |
| 2014-11-28 | CWEI@2004-01-02 | CWEI | -0.08333 | -25.6% | 2.1313% | 23.2% |  |
| 2014-11-28 | PETD@2004-01-02 | PDCE | -0.08769 | -23.4% | 2.0528% | 22.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.36 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **93,109**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
