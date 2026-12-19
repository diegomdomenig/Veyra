# r2_an32_pt_rev_own_prev__own_w21

As own over 21 sessions (the old dx_pt_rev_mom window).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.61 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.81 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 38% / 2% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.29 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 3.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 2.22% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 1.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.65 |
| best-gross half-life | 5 | 20 |
| Sharpe, gross, unsmoothed | 0.77 | 0.47 |
| residual Sharpe after momentum and reversal | 0.61 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.70 |
| rank IC x 100 | 0.26 | 0.24 |
| IC t-stat | 4.29 | 3.14 |
| P&L t-stat, gross, unsmoothed | 2.25 | 1.40 |
| Sharpe, gross, best-net half-life | 0.78 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.46 |
| best-net half-life | 20 | 20 |
| style R² | 0.42 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.81 | **0.61** | 0.54 | 0.17 | 0.24 |
| unsmoothed (h0) | 0.77 | 0.49 | 0.55 | 0.37 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.04 | 0.09 | 0.04 | -0.05 | 0.03 | 0.62 | -0.09 | 0.29 | 0.07 | -0.27 | -0.22 | -0.20 | -0.14 | 0.17 | 0.42 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.77 | 0.71% | 3.67% | 29.1% |
| 2 | 0.27 | 0.69 | 1.46% | 2.04% | 16.2% |
| 5 | 0.47 | 0.81 | 2.38% | 1.47% | 11.7% |
| 10 | 0.52 | 0.81 | 2.42% | 1.08% | 8.6% |
| 20 | 0.54 | 0.78 | 2.22% | 0.78% | 6.2% |
| 40 | 0.49 | 0.71 | 1.91% | 0.58% | 4.6% |
| 60 | 0.46 | 0.66 | 1.75% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.22 | 0.20 | 0.21 | 0.19 | 0.15 | 0.18 | 0.20 | 0.16 | 0.22 | 0.21 | 0.19 | 0.19 | 0.16 | 0.20 | 0.16 | 0.17 | 0.14 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.24 | 0.59 | 1.71 | 0.16 | 1.17 | 0.74 |
| 2013 | 0.57 | 1.25 | 0.67 | 1.93 | 0.81 | 1.18 | 0.82 |
| 2014 | 0.14 | 0.57 | 0.21 | 1.31 | 0.52 | 0.16 | -0.12 |
| 2015 | 0.33 | 2.38 | 2.08 | 2.68 | 2.15 | 1.99 | 1.78 |
| 2016 | 0.06 | -0.72 | -1.01 | -0.31 | -0.79 | -0.57 | -0.78 |
| 2017 | -0.18 | -0.16 | -0.38 | -1.83 | -2.28 | 0.57 | 0.37 |
| 2018 | 0.05 | 0.62 | 0.29 | 0.39 | -0.28 | 0.75 | 0.51 |
| 2019 | 0.26 | 1.08 | 0.66 | 0.71 | -0.11 | 0.17 | -0.08 |
| 2020 | 0.74 | 1.97 | 1.64 | 2.46 | 1.87 | 1.45 | 1.22 |
| 2021 | 0.30 | 1.35 | 0.88 | 0.57 | -0.28 | 1.68 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.81

- Top 1% of name-days: 28% of the gross P&L (38% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 3.90% against 4.10%).
- Against the market: long side 1.67% a year (Sharpe 0.41), short side 2.41% (Sharpe 0.62; positive = its names lagged the market); long share 41%. Raw: long 9.14%, short -5.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.09% | -0.05 | 0.13 |
| mid | 25% | 1.01% | 0.36 | 0.29 |
| high | 78% | 3.18% | 0.81 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.516% | 12.6% | 479 |
| ATW@2004-01-02 | ATW | -0.403% | -9.8% | 1369 |
| GBT@2015-08-12 | GBT | 0.285% | 6.9% | 1021 |
| ACOR@2006-02-10 | ACOR | -0.284% | -6.9% | 1596 |
| SOLR@2008-07-24 |  | -0.267% | -6.5% | 449 |
| AXON@2015-06-11 | AXON | -0.266% | -6.5% | 79 |
| SPWRA@2008-09-30 | SPWR | 0.249% | 6.1% | 1709 |
| AMD@2004-01-02 | AMD | 0.237% | 5.8% | 1432 |
| ANET@2014-06-06 | ANET | 0.188% | 4.6% | 1512 |
| KITE@2014-06-20 | KITE | -0.184% | -4.5% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.12177 | -35.5% | 4.3233% | 10.6% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | -0.06498 | -34.1% | 2.2141% | 5.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01854 | -92.8% | -1.7197% | -4.2% | yes |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.02723 | -61.6% | 1.6783% | 4.1% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.08234 | -20.4% | -1.6772% | -4.1% |  |
| 2018-01-09 | GBT@2015-08-12 | GBT | 0.08490 | 19.1% | 1.6187% | 4.0% |  |
| 2018-01-10 | GBT@2015-08-12 | GBT | 0.09001 | 17.6% | 1.5845% | 3.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02128 | 73.9% | 1.5718% | 3.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01887 | 71.9% | -1.3577% | -3.3% |  |
| 2017-03-31 | ACOR@2006-02-10 | ACOR | 0.05806 | -21.5% | -1.2481% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 16% of the gross P&L (24% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 4.15% against 4.61%).
- Against the market: long side 3.07% a year (Sharpe 0.65), short side 1.54% (Sharpe 0.36; positive = its names lagged the market); long share 67%. Raw: long 10.59%, short -5.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.09% | 0.04 | 0.13 |
| mid | 31% | 1.45% | 0.42 | 0.28 |
| high | 67% | 3.08% | 0.71 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.610% | 13.2% | 833 |
| ATW@2004-01-02 | ATW | -0.479% | -10.4% | 276 |
| GBT@2015-08-12 | GBT | 0.318% | 6.9% | 362 |
| AXON@2015-06-11 | AXON | -0.278% | -6.0% | 12 |
| GPRO@2014-06-26 | GPRO | 0.266% | 5.8% | 268 |
| PCG@2004-01-02 | PCG | 0.236% | 5.1% | 947 |
| DVN@2004-01-02 | DVN | -0.234% | -5.1% | 924 |
| ACOR@2006-02-10 | ACOR | -0.231% | -5.0% | 147 |
| RICE@2014-01-24 | RICE | -0.192% | -4.2% | 51 |
| GMCR@2004-01-02 | GMCR | -0.191% | -4.1% | 333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.06465 | 73.9% | 4.7746% | 10.4% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.16044 | 16.7% | -2.6819% | -5.8% |  |
| 2018-01-10 | GBT@2015-08-12 | GBT | 0.11692 | 17.6% | 2.0583% | 4.5% |  |
| 2018-01-09 | GBT@2015-08-12 | GBT | 0.10327 | 19.1% | 1.9689% | 4.3% |  |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | -0.13576 | 13.5% | -1.8387% | -4.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.02388 | 71.9% | -1.7178% | -3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01846 | -92.8% | -1.7120% | -3.7% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.02114 | 74.6% | 1.5768% | 3.4% |  |
| 2017-05-23 | AKS@2004-01-02 | AKS | 0.17564 | 8.6% | 1.5191% | 3.3% |  |
| 2017-02-21 | SPWRA@2008-09-30 | SPWR | -0.16187 | 8.7% | -1.4156% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.32 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **91,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
