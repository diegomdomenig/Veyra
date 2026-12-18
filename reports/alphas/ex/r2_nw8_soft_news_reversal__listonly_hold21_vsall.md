# r2_nw8_soft_news_reversal__listonly_hold21_vsall

Minus z[k] of LIST-only moves (|z[k]| >= 1) held flat 21 sessions, against every other name at 0 (event study: reverts through k+22).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.56 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.81 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 20% / 12% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 1.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.55 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.36 | 0.22 |
| residual Sharpe after momentum and reversal | 0.56 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.58 |
| rank IC x 100 | 0.01 | 0.12 |
| IC t-stat | 0.04 | 1.24 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.77 |
| Sharpe, gross, best-net half-life | 0.64 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.21 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.74 | **0.56** | -0.07 | 0.20 | 0.16 |
| unsmoothed (h0) | 0.36 | -0.03 | -0.02 | 0.32 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | -0.08 | -0.02 | 0.05 | 0.06 | -0.30 | -0.22 | -0.04 | -0.21 | 0.08 | 0.20 | 0.18 | 0.13 | -0.01 | 0.21 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.36 | -1.58% | 2.17% | 17.2% |
| 2 | -0.17 | 0.65 | -0.36% | 1.52% | 12.1% |
| 5 | -0.00 | 0.74 | -0.00% | 1.25% | 9.9% |
| 10 | 0.05 | 0.73 | 0.08% | 1.01% | 8.0% |
| 20 | 0.05 | 0.64 | 0.08% | 0.76% | 6.0% |
| 40 | -0.06 | 0.43 | -0.10% | 0.57% | 4.6% |
| 60 | -0.12 | 0.33 | -0.20% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.03 | -0.00 | 0.03 | 0.07 | -0.02 | -0.03 | -0.05 | -0.03 | 0.05 | 0.02 | -0.01 | -0.01 | 0.02 | 0.10 | 0.07 | -0.02 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.48 | -0.35 | -0.52 | -1.84 | 1.28 | 0.65 |
| 2013 | -0.33 | 2.07 | 1.26 | 0.92 | -0.32 | 1.69 | 1.07 |
| 2014 | -0.22 | 0.04 | -0.76 | 0.04 | -1.07 | 0.05 | -0.59 |
| 2015 | -0.26 | 0.66 | -0.07 | -0.01 | -1.06 | 0.64 | 0.06 |
| 2016 | -0.07 | 1.40 | 0.64 | 1.05 | -0.09 | 0.74 | 0.14 |
| 2017 | 0.30 | -0.56 | -1.53 | -0.35 | -1.79 | -0.45 | -1.16 |
| 2018 | 0.27 | 1.03 | -0.08 | 0.86 | -0.70 | 1.19 | 0.42 |
| 2019 | 0.07 | 0.85 | -0.01 | -0.53 | -1.79 | 1.23 | 0.57 |
| 2020 | -0.03 | 0.70 | 0.23 | 0.95 | 0.31 | 0.33 | -0.09 |
| 2021 | 0.27 | 0.90 | 0.11 | 0.64 | -0.42 | 0.09 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.74

- Top 1% of name-days: 30% of the gross P&L (20% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.56% against 1.50%).
- Against the market: long side 0.09% a year (Sharpe 0.05), short side 1.41% (Sharpe 0.83; positive = its names lagged the market); long share 6%. Raw: long 7.95%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.40% | 0.39 | 0.24 |
| mid | 34% | 0.50% | 0.42 | 0.30 |
| high | 40% | 0.59% | 0.48 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | -0.068% | -4.5% | 1490 |
| ARIA@2004-01-02 |  | 0.064% | 4.2% | 1257 |
| ITMN@2004-01-02 |  | -0.061% | -4.1% | 691 |
| GPRO@2014-06-26 | GPRO | 0.056% | 3.7% | 1244 |
| MCP@2010-07-29 | MCP | 0.051% | 3.4% | 524 |
| ABX@2004-01-02 | GOLD | 0.048% | 3.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 3.0% | 2331 |
| WFR@2004-01-02 | SUNE | -0.044% | -2.9% | 671 |
| SOLR@2008-07-24 |  | 0.044% | 2.9% | 506 |
| INSY@2013-05-02 | INSY | 0.043% | 2.9% | 1176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00260 | 170.8% | -0.4438% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 230.9% | -0.3458% | -2.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00357 | -84.5% | 0.3015% | 2.0% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00407 | -66.0% | 0.2684% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00271 | 97.6% | 0.2644% | 1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00173 | 140.1% | 0.2428% | 1.6% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | 0.00412 | -58.1% | -0.2391% | -1.6% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00306 | 74.1% | -0.2267% | -1.5% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00450 | -48.9% | 0.2198% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00158 | 134.8% | -0.2133% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 3% of the gross P&L (22% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.11% against 0.84%).
- Against the market: long side -0.37% a year (Sharpe -0.20), short side 1.22% (Sharpe 0.66; positive = its names lagged the market); long share -44%. Raw: long 7.49%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.08% | -0.07 | 0.24 |
| mid | 57% | 0.48% | 0.37 | 0.30 |
| high | 53% | 0.45% | 0.33 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.088% | -10.4% | 691 |
| GPRO@2014-06-26 | GPRO | 0.079% | 9.4% | 1244 |
| LCC@2005-09-27 | AAL | 0.062% | 7.3% | 2516 |
| ABX@2004-01-02 | GOLD | 0.061% | 7.2% | 2517 |
| SWN@2004-01-02 | SWN | 0.059% | 7.0% | 1702 |
| CLVS@2011-11-16 | CLVS | 0.057% | 6.7% | 1913 |
| OSTK@2004-01-02 | OSTK | -0.055% | -6.6% | 2181 |
| KMRT@2004-01-02 | SHLD | -0.054% | -6.4% | 1490 |
| INSY@2013-05-02 | INSY | 0.053% | 6.3% | 1176 |
| SOLR@2008-07-24 |  | 0.052% | 6.1% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00437 | 170.8% | -0.7463% | -8.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00165 | 230.9% | -0.3803% | -4.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00189 | 193.5% | -0.3664% | -4.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00406 | 85.3% | -0.3466% | -4.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00280 | 121.7% | 0.3411% | 4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00293 | 98.0% | 0.2871% | 3.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00271 | 103.9% | -0.2811% | -3.3% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00410 | -62.2% | -0.2551% | -3.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00259 | 96.0% | -0.2486% | -2.9% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | 0.00383 | -58.1% | -0.2226% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.04 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **66,481**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
