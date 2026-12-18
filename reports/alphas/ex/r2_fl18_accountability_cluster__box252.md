# r2_fl18_accountability_cluster__box252

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; held flat for 252 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -396% / 26% / -90% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.96 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0077 / -2.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.19 |
| residual Sharpe after momentum and reversal | 0.35 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.18 |
| rank IC x 100 | -0.36 | 0.12 |
| IC t-stat | -1.96 | 1.04 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.55 |
| Sharpe, gross, best-net half-life | 0.31 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.00 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.35** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.35 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.21 | 0.11 | -0.02 | -0.16 | -0.06 | 0.03 | -0.06 | 0.15 | 0.01 | 0.05 | 0.11 | 0.08 | -0.06 | 0.07 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.32 | 0.03% | 0.41% | 3.2% |
| 2 | 0.02 | 0.31 | 0.05% | 0.35% | 2.8% |
| 5 | -0.01 | 0.27 | -0.03% | 0.34% | 2.7% |
| 10 | -0.05 | 0.23 | -0.10% | 0.32% | 2.6% |
| 20 | -0.08 | 0.19 | -0.17% | 0.31% | 2.5% |
| 40 | -0.11 | 0.17 | -0.22% | 0.31% | 2.4% |
| 60 | -0.11 | 0.17 | -0.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.35 | -0.36 | -0.37 | -0.36 | -0.35 | -0.34 | -0.32 | -0.32 | -0.31 | -0.32 | -0.32 | -0.32 | -0.33 | -0.33 | -0.33 | -0.32 | -0.32 | -0.31 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.67 | -1.07 | -1.49 | -1.07 | -1.49 | -1.14 | -1.52 |
| 2013 | 0.03 | 0.87 | 0.46 | 0.87 | 0.46 | 0.83 | 0.45 |
| 2014 | -0.63 | 1.05 | 0.63 | 1.05 | 0.63 | 1.05 | 0.66 |
| 2015 | -0.48 | 0.19 | -0.13 | 0.19 | -0.13 | 0.13 | -0.16 |
| 2016 | 0.22 | 0.66 | 0.34 | 0.66 | 0.34 | 0.72 | 0.42 |
| 2017 | -0.50 | -0.68 | -1.01 | -0.68 | -1.01 | -0.73 | -1.03 |
| 2018 | 0.49 | 2.27 | 1.94 | 2.27 | 1.94 | 2.29 | 1.99 |
| 2019 | -0.12 | -0.71 | -1.03 | -0.71 | -1.03 | -0.87 | -1.17 |
| 2020 | -0.34 | -0.41 | -0.68 | -0.41 | -0.68 | -0.34 | -0.60 |
| 2021 | -1.57 | 0.97 | 0.75 | 0.97 | 0.75 | 0.98 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -396% of the gross P&L (26% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.51% against 0.68%).
- Against the market: long side 0.14% a year (Sharpe 0.09), short side 0.52% (Sharpe 0.19; positive = its names lagged the market); long share 21%. Raw: long 8.01%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.20% | 0.14 | 0.40 |
| mid | 45% | 0.31% | 0.22 | 0.33 |
| high | 26% | 0.18% | 0.14 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.131% | -19.2% | 547 |
| PTC@2004-01-02 | PAR | -0.115% | -16.8% | 442 |
| CWEI@2004-01-02 |  | -0.111% | -16.2% | 1340 |
| ADPT@2014-06-25 | ADPT | 0.106% | 15.5% | 442 |
| MARA@2014-07-28 | MARA | -0.105% | -15.4% | 251 |
| TEN@2004-01-02 | TEN | 0.102% | 15.0% | 2181 |
| ERI@2014-09-22 | CZR | -0.095% | -13.9% | 1177 |
| ANF@2004-01-02 | ANF | -0.094% | -13.8% | 2517 |
| NSTG@2013-06-26 | NSTG | -0.087% | -12.7% | 695 |
| NVAX@2004-01-02 | NVAX | -0.085% | -12.5% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00270 | 199.7% | -0.5395% | -7.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00307 | 170.8% | -0.5235% | -7.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00571 | -75.9% | 0.4337% | 6.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00498 | 81.6% | -0.4064% | -6.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00472 | 85.8% | -0.4047% | -5.9% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00606 | 64.9% | -0.3931% | -5.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00451 | 76.2% | -0.3435% | -5.0% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00553 | 59.9% | -0.3314% | -4.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00353 | -92.8% | 0.3273% | 4.8% | yes |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00416 | 74.6% | -0.3099% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.30 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **13,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
