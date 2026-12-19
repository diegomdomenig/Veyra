# r2_fc35_inventory_surprise_10q__hold60

-SUR(d), d = 365 x inventory / cogs_ttm (else inventory / revenue_ttm), the seasonal surprise standardised by its previous 8 values, public by the 10-Q; SIC 20-39 or 50-59 and inventory / assets > 5%; held flat 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 12% / 27% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.60 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.62 |
| residual Sharpe after momentum and reversal | 0.44 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.62 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.84 | 1.83 |
| P&L t-stat, gross, unsmoothed | 1.60 | 1.98 |
| Sharpe, gross, best-net half-life | 0.37 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.44** | 0.09 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.51 | 0.44 | 0.09 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.02 | -0.01 | 0.01 | -0.05 | 0.20 | 0.00 | -0.02 | 0.11 | -0.09 | -0.09 | -0.05 | -0.02 | 0.13 | 0.08 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.51 | -0.33% | 0.95% | 7.6% |
| 2 | -0.15 | 0.37 | -0.25% | 0.63% | 5.0% |
| 5 | -0.17 | 0.25 | -0.29% | 0.48% | 3.8% |
| 10 | -0.20 | 0.17 | -0.35% | 0.40% | 3.1% |
| 20 | -0.21 | 0.12 | -0.37% | 0.34% | 2.7% |
| 40 | -0.26 | 0.06 | -0.45% | 0.31% | 2.5% |
| 60 | -0.28 | 0.02 | -0.51% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.09 | 0.06 | 0.06 | 0.08 | 0.07 | 0.06 | 0.06 | 0.05 | 0.03 | 0.04 | 0.05 | 0.04 | 0.04 | 0.02 | 0.02 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.11 | -0.49 | 0.11 | -0.49 | -0.03 | -0.44 |
| 2013 | -0.02 | 0.44 | -0.43 | 0.44 | -0.43 | 0.46 | -0.17 |
| 2014 | 0.24 | 1.74 | 0.92 | 1.74 | 0.92 | 1.48 | 0.87 |
| 2015 | 0.32 | 1.42 | 0.59 | 1.42 | 0.59 | 1.13 | 0.51 |
| 2016 | 0.18 | 1.21 | 0.42 | 1.21 | 0.42 | 1.33 | 0.71 |
| 2017 | -0.02 | -0.58 | -1.41 | -0.58 | -1.41 | -0.89 | -1.53 |
| 2018 | 0.24 | 1.65 | 0.95 | 1.65 | 0.95 | 1.12 | 0.60 |
| 2019 | -0.15 | -0.06 | -0.70 | -0.06 | -0.70 | -0.36 | -0.85 |
| 2020 | -0.18 | -0.78 | -1.30 | -0.78 | -1.30 | -0.68 | -1.08 |
| 2021 | 0.23 | 0.89 | 0.22 | 0.89 | 0.22 | 0.95 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -4% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.88% against 0.87%).
- Against the market: long side 1.17% a year (Sharpe 0.56), short side -0.30% (Sharpe -0.15; positive = its names lagged the market); long share 135%. Raw: long 8.44%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.57% | 0.54 | 0.30 |
| mid | 45% | 0.39% | 0.37 | 0.29 |
| high | -10% | -0.09% | -0.08 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.136% | 15.5% | 1937 |
| PLCE@2004-01-02 | PLCE | -0.125% | -14.3% | 2049 |
| HPQ@2004-01-02 | HPQ | 0.125% | 14.3% | 2285 |
| FSLR@2006-11-17 | FSLR | 0.121% | 13.9% | 1783 |
| JCP@2004-01-02 | JCP | -0.101% | -11.6% | 1240 |
| SOLR@2008-07-24 |  | 0.078% | 8.9% | 60 |
| JOYG@2004-01-02 |  | 0.077% | 8.8% | 1195 |
| AIR@2004-01-02 | AIR | -0.076% | -8.7% | 1937 |
| DXPE@2004-01-02 | DXPE | -0.075% | -8.5% | 1502 |
| ABMD@2004-01-02 | ABMD | 0.074% | 8.5% | 1700 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.01967 | 29.2% | 0.5744% | 6.6% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | 0.02654 | -19.7% | -0.5232% | -6.0% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.02462 | 15.7% | -0.3876% | -4.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00386 | -92.8% | 0.3585% | 4.1% | yes |
| 2012-11-29 | KSS@2004-01-02 | KSS | -0.02650 | -12.0% | 0.3175% | 3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00291 | 103.9% | -0.3026% | -3.5% |  |
| 2012-02-21 | JWN@2004-01-02 | JWN | -0.08832 | 3.2% | -0.2850% | -3.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00330 | 84.2% | -0.2775% | -3.2% |  |
| 2012-07-18 | GWW@2004-01-02 | GWW | -0.02302 | 11.4% | -0.2631% | -3.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00277 | 92.8% | 0.2574% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.11 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **85,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
