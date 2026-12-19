# r2_an35_pt_breadth__large

As main, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 17% / 49% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 43% |
| event IC (scored names only), mean / t-stat | 0.0084 / 3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | 0.39 |
| residual Sharpe after momentum and reversal | 0.34 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.42 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 2.51 | 2.51 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.22 |
| Sharpe, gross, best-net half-life | 0.51 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.34** | 0.63 | 0.01 | 0.74 |
| unsmoothed (h0) | 0.46 | 0.39 | 0.46 | -0.08 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.17 | 0.06 | -0.04 | -0.02 | 0.80 | -0.03 | 0.38 | 0.17 | -0.40 | -0.33 | -0.32 | -0.26 | 0.29 | 0.73 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.46 | -0.38% | 1.40% | 11.1% |
| 2 | -0.02 | 0.41 | -0.04% | 0.94% | 7.5% |
| 5 | 0.04 | 0.40 | 0.11% | 0.76% | 6.0% |
| 10 | 0.10 | 0.40 | 0.29% | 0.63% | 5.0% |
| 20 | 0.17 | 0.42 | 0.52% | 0.51% | 4.0% |
| 40 | 0.27 | 0.48 | 0.88% | 0.41% | 3.2% |
| 60 | 0.33 | 0.51 | 1.10% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.26 | 0.26 | 0.24 | 0.26 | 0.26 | 0.24 | 0.22 | 0.23 | 0.22 | 0.20 | 0.23 | 0.25 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.01 | -0.24 | -0.12 | -0.86 | -0.01 | -0.24 |
| 2013 | 0.58 | 0.99 | 0.74 | 1.48 | 0.66 | 0.99 | 0.74 |
| 2014 | -0.16 | 0.62 | 0.28 | 1.31 | 0.32 | 0.62 | 0.28 |
| 2015 | 0.12 | 1.40 | 1.18 | 1.41 | 0.72 | 1.40 | 1.18 |
| 2016 | 0.03 | -0.65 | -0.92 | -1.16 | -1.98 | -0.65 | -0.92 |
| 2017 | -0.34 | 0.94 | 0.68 | 1.22 | 0.61 | 0.94 | 0.68 |
| 2018 | 0.53 | 1.19 | 1.01 | 0.83 | 0.26 | 1.19 | 1.01 |
| 2019 | 0.17 | -0.46 | -0.62 | -0.44 | -0.99 | -0.46 | -0.62 |
| 2020 | 0.47 | 0.50 | 0.38 | 0.11 | -0.27 | 0.50 | 0.38 |
| 2021 | 0.66 | 0.98 | 0.82 | 0.64 | 0.09 | 0.98 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -63% of the gross P&L (17% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.72% against 1.71%).
- Against the market: long side 0.87% a year (Sharpe 0.30), short side 0.84% (Sharpe 0.39; positive = its names lagged the market); long share 51%. Raw: long 8.74%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.09% | -0.33 | 0.04 |
| mid | 15% | 0.26% | 0.29 | 0.25 |
| high | 90% | 1.55% | 0.52 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.110% | 6.4% | 1279 |
| NVDA@2004-01-02 | NVDA | 0.102% | 6.0% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.096% | 5.6% | 2517 |
| AMD@2004-01-02 | AMD | 0.088% | 5.1% | 1532 |
| SHOP@2015-05-21 | SHOP | 0.083% | 4.8% | 1362 |
| FB@2012-05-18 | FB | 0.083% | 4.8% | 2162 |
| AMZN@2004-01-02 | AMZN | 0.082% | 4.8% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.075% | 4.4% | 2430 |
| Z@2011-07-20 | Z | 0.064% | 3.8% | 2119 |
| SDRL@2010-04-15 | SDRL | 0.054% | 3.2% | 1108 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00637 | 71.9% | -0.4583% | -2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00327 | 74.6% | -0.2436% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00219 | 98.0% | 0.2151% | 1.3% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.00942 | 21.4% | -0.2017% | -1.2% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00455 | 44.0% | -0.2000% | -1.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.00685 | 28.0% | 0.1918% | 1.1% |  |
| 2016-10-06 | TWTR@2013-11-07 | TWTR | -0.00946 | -20.1% | 0.1901% | 1.1% |  |
| 2020-11-25 | WORK@2019-06-20 | WORK | -0.00502 | 37.6% | -0.1888% | -1.1% |  |
| 2018-01-24 | PBYI@2012-10-19 | PBYI | 0.00607 | -28.8% | -0.1750% | -1.0% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | -0.00643 | -26.8% | 0.1724% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -3% of the gross P&L (13% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.17% against 1.27%).
- Against the market: long side 0.63% a year (Sharpe 0.21), short side 0.63% (Sharpe 0.28; positive = its names lagged the market); long share 50%. Raw: long 8.51%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.09% | -0.35 | 0.02 |
| mid | 15% | 0.20% | 0.20 | 0.22 |
| high | 92% | 1.17% | 0.46 | 0.75 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.134% | 10.5% | 2493 |
| NFLX@2004-01-02 | NFLX | 0.119% | 9.4% | 2479 |
| KITE@2014-06-20 |  | 0.115% | 9.0% | 264 |
| AMD@2004-01-02 | AMD | 0.088% | 6.9% | 1525 |
| FL@2004-01-02 | FL | 0.081% | 6.3% | 2123 |
| SHOP@2015-05-21 | SHOP | 0.075% | 5.9% | 1308 |
| FSLR@2006-11-17 | FSLR | 0.073% | 5.7% | 2135 |
| AAPL@2004-01-02 | AAPL | 0.072% | 5.6% | 2517 |
| CMG@2006-01-26 | CMG | 0.069% | 5.4% | 2513 |
| GLNG@2004-01-02 | GLNG | -0.060% | -4.7% | 1549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.02432 | 28.0% | 0.6809% | 5.3% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01619 | -27.9% | 0.4521% | 3.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00454 | 95.2% | 0.4323% | 3.4% |  |
| 2017-10-27 | FSLR@2006-11-17 | FSLR | 0.01554 | 20.3% | 0.3162% | 2.5% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | -0.01147 | -26.8% | 0.3073% | 2.4% |  |
| 2017-10-31 | UARM@2005-11-18 | UA | -0.01338 | -21.8% | 0.2914% | 2.3% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | -0.01704 | -16.4% | 0.2789% | 2.2% |  |
| 2015-10-23 | P@2011-06-15 | P | 0.00774 | -35.4% | -0.2743% | -2.2% |  |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | 0.01800 | 13.5% | 0.2438% | 1.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00436 | -51.9% | 0.2262% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.17 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **92,605**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
