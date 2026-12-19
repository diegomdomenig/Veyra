# r2_fc35_inventory_surprise_10q__g4_h90

__g4 at DECAY 90 (plateau; the next 10-Q replaces the quarter); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.77 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 5.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.59 |
| residual Sharpe after momentum and reversal | 0.50 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.64 |
| rank IC x 100 | 0.31 | 0.34 |
| IC t-stat | 4.77 | 4.88 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.73 |
| Sharpe, gross, best-net half-life | 0.62 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.28 |
| best-net half-life | 0 | 0 |
| style R² | 0.35 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.50** | 0.29 | -0.00 | 0.32 |
| unsmoothed (h0) | 0.62 | 0.50 | 0.29 | -0.00 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | 0.00 | -0.00 | 0.00 | -0.06 | 0.50 | -0.00 | 0.04 | 0.21 | -0.19 | -0.16 | -0.04 | -0.03 | 0.22 | 0.35 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.62 | 0.56% | 0.61% | 4.8% |
| 2 | 0.22 | 0.53 | 0.50% | 0.47% | 3.8% |
| 5 | 0.19 | 0.47 | 0.44% | 0.42% | 3.3% |
| 10 | 0.15 | 0.42 | 0.36% | 0.38% | 3.0% |
| 20 | 0.13 | 0.38 | 0.30% | 0.34% | 2.7% |
| 40 | 0.12 | 0.36 | 0.29% | 0.32% | 2.5% |
| 60 | 0.13 | 0.37 | 0.31% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.29 | 0.28 | 0.27 | 0.27 | 0.28 | 0.28 | 0.28 | 0.26 | 0.26 | 0.26 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.13 | 1.59 | 2.13 | 1.59 | 2.13 | 1.59 |
| 2013 | 0.11 | 0.41 | -0.21 | 0.41 | -0.21 | 0.41 | -0.21 |
| 2014 | 0.46 | 1.40 | 0.86 | 1.40 | 0.86 | 1.40 | 0.86 |
| 2015 | 0.62 | 1.45 | 0.97 | 1.45 | 0.97 | 1.45 | 0.97 |
| 2016 | 0.15 | -0.79 | -1.24 | -0.79 | -1.24 | -0.79 | -1.24 |
| 2017 | 0.62 | 2.04 | 1.53 | 2.04 | 1.53 | 2.04 | 1.53 |
| 2018 | 0.28 | 0.98 | 0.56 | 0.98 | 0.56 | 0.98 | 0.56 |
| 2019 | 0.07 | 0.26 | -0.11 | 0.26 | -0.11 | 0.26 | -0.11 |
| 2020 | -0.10 | -1.00 | -1.22 | -1.00 | -1.22 | -1.00 | -1.22 |
| 2021 | 0.50 | 2.16 | 1.80 | 2.16 | 1.80 | 2.16 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: -56% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.53% against 1.42%).
- Against the market: long side 1.60% a year (Sharpe 0.77), short side -0.20% (Sharpe -0.10; positive = its names lagged the market); long share 114%. Raw: long 9.48%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.05 | 0.37 |
| mid | 62% | 0.88% | 0.74 | 0.32 |
| high | 33% | 0.47% | 0.46 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.107% | -7.5% | 2285 |
| UCTT@2004-03-25 | UCTT | 0.085% | 6.0% | 1195 |
| REGI@2012-01-19 | REGI | 0.081% | 5.7% | 1677 |
| SPWRA@2008-09-30 | SPWR | 0.081% | 5.7% | 2206 |
| TSLA@2010-06-29 | TSLA | 0.078% | 5.5% | 2420 |
| PLCE@2004-01-02 | PLCE | -0.077% | -5.5% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.077% | -5.5% | 2496 |
| MTW@2004-01-02 | MTW | -0.072% | -5.1% | 2273 |
| SOLR@2008-07-24 |  | 0.069% | 4.9% | 300 |
| TNDM@2013-11-14 | TNDM | 0.068% | 4.8% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00368 | -92.8% | 0.3417% | 2.4% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00280 | 103.9% | -0.2909% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00210 | 134.8% | -0.2830% | -2.0% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00417 | 58.7% | 0.2447% | 1.7% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00435 | 55.5% | -0.2414% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00208 | 114.4% | -0.2377% | -1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00269 | 84.2% | -0.2262% | -1.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00394 | -55.0% | 0.2166% | 1.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00380 | -51.9% | 0.1971% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00205 | 92.7% | -0.1903% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.44 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **86,529**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
