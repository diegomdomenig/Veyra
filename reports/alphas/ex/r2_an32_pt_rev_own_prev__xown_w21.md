# r2_an32_pt_rev_own_prev__xown_w21

As xown over 21 sessions (window and own return).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.56 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 31% / 29% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.09 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 3.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.89% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.52 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.54 | 0.23 |
| residual Sharpe after momentum and reversal | 0.56 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.56 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 4.09 | 3.08 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.68 |
| Sharpe, gross, best-net half-life | 0.65 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.35 |
| best-net half-life | 20 | 20 |
| style R² | 0.51 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.65 | **0.56** | 0.70 | -0.01 | 0.51 |
| unsmoothed (h0) | 0.54 | 0.38 | 0.60 | 0.05 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.09 | 0.07 | -0.07 | -0.02 | 0.69 | -0.01 | 0.29 | 0.15 | -0.29 | -0.26 | -0.23 | -0.17 | 0.19 | 0.51 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.54 | -0.53% | 3.40% | 27.0% |
| 2 | 0.06 | 0.47 | 0.32% | 1.95% | 15.5% |
| 5 | 0.27 | 0.60 | 1.38% | 1.42% | 11.3% |
| 10 | 0.38 | 0.65 | 1.84% | 1.05% | 8.3% |
| 20 | 0.43 | 0.65 | 1.89% | 0.75% | 6.0% |
| 40 | 0.42 | 0.62 | 1.80% | 0.56% | 4.5% |
| 60 | 0.40 | 0.58 | 1.69% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.20 | 0.21 | 0.19 | 0.17 | 0.15 | 0.16 | 0.21 | 0.18 | 0.21 | 0.21 | 0.20 | 0.22 | 0.19 | 0.17 | 0.16 | 0.15 | 0.14 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.73 | 0.39 | 0.64 | -0.57 | 0.73 | 0.39 |
| 2013 | 0.54 | 1.28 | 0.94 | 2.08 | 1.00 | 1.28 | 0.94 |
| 2014 | 0.24 | 0.54 | 0.25 | 1.56 | 0.80 | 0.54 | 0.25 |
| 2015 | 0.38 | 1.79 | 1.58 | 2.67 | 2.11 | 1.79 | 1.58 |
| 2016 | 0.01 | -0.76 | -0.96 | -0.29 | -0.75 | -0.76 | -0.96 |
| 2017 | -0.28 | 0.77 | 0.59 | -1.64 | -2.11 | 0.77 | 0.59 |
| 2018 | 0.02 | 0.83 | 0.60 | 0.09 | -0.53 | 0.83 | 0.60 |
| 2019 | 0.20 | -0.29 | -0.53 | 0.21 | -0.58 | -0.29 | -0.53 |
| 2020 | 0.63 | 0.91 | 0.74 | 1.59 | 0.99 | 0.91 | 0.74 |
| 2021 | 0.27 | 1.23 | 0.96 | -0.19 | -0.99 | 1.23 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.65

- Top 1% of name-days: -12% of the gross P&L (31% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 3.03% against 2.89%).
- Against the market: long side 1.41% a year (Sharpe 0.42), short side 1.47% (Sharpe 0.43; positive = its names lagged the market); long share 49%. Raw: long 9.29%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.13% | -0.08 | 0.15 |
| mid | 46% | 1.33% | 0.62 | 0.30 |
| high | 58% | 1.68% | 0.53 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.361% | 12.5% | 479 |
| VRX@2004-01-02 | BHC | 0.202% | 7.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.198% | 6.8% | 1532 |
| ATW@2004-01-02 |  | -0.189% | -6.5% | 1469 |
| NKTR@2004-01-02 | NKTR | -0.180% | -6.2% | 2363 |
| FSLR@2006-11-17 | FSLR | 0.149% | 5.2% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.146% | 5.0% | 1032 |
| NVDA@2004-01-02 | NVDA | 0.144% | 5.0% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.143% | -5.0% | 2053 |
| TDSC@2004-01-02 | DDD | 0.141% | 4.9% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.09584 | -35.5% | 3.4027% | 11.8% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.02100 | -61.6% | 1.2947% | 4.5% |  |
| 2017-11-09 | MNK@2013-07-01 | MNK | -0.08152 | 11.1% | -0.9058% | -3.1% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.03164 | -26.1% | 0.8248% | 2.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00680 | 112.4% | -0.7640% | -2.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00633 | 114.4% | -0.7242% | -2.5% |  |
| 2016-01-19 | HDP@2014-12-12 | HDP | -0.01928 | -37.0% | 0.7134% | 2.5% |  |
| 2017-11-07 | PTBI@2014-12-19 | ABEO | 0.05806 | -12.1% | -0.7035% | -2.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00776 | 87.7% | -0.6807% | -2.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00817 | 81.6% | -0.6668% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -1% of the gross P&L (23% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.74% against 3.11%).
- Against the market: long side 2.09% a year (Sharpe 0.47), short side 1.02% (Sharpe 0.24; positive = its names lagged the market); long share 67%. Raw: long 9.61%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.08% | 0.04 | 0.13 |
| mid | 23% | 0.71% | 0.22 | 0.28 |
| high | 75% | 2.32% | 0.55 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.505% | 16.2% | 833 |
| ATW@2004-01-02 | ATW | -0.495% | -15.9% | 276 |
| GBT@2015-08-12 | GBT | 0.298% | 9.6% | 362 |
| GPRO@2014-06-26 | GPRO | 0.255% | 8.2% | 268 |
| ACOR@2006-02-10 | ACOR | -0.241% | -7.7% | 147 |
| DVN@2004-01-02 | DVN | -0.215% | -6.9% | 924 |
| ANET@2014-06-06 | ANET | 0.185% | 5.9% | 613 |
| CPA@2005-12-15 | CPA | 0.179% | 5.7% | 725 |
| MW@2004-01-02 | TLRD | -0.178% | -5.7% | 102 |
| RICE@2014-01-24 | RICE | -0.178% | -5.7% | 51 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.06489 | 73.9% | 4.7924% | 15.4% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.12211 | 16.7% | -2.0412% | -6.6% |  |
| 2018-01-10 | GBT@2015-08-12 | GBT | 0.11261 | 17.6% | 1.9823% | 6.4% |  |
| 2018-01-09 | GBT@2015-08-12 | GBT | 0.10014 | 19.1% | 1.9093% | 6.1% |  |
| 2017-07-18 | NFLX@2004-01-02 | NFLX | -0.13184 | 13.5% | -1.7856% | -5.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.02284 | 71.9% | -1.6427% | -5.3% |  |
| 2017-05-23 | AKS@2004-01-02 | AKS | 0.17834 | 8.6% | 1.5424% | 5.0% |  |
| 2016-12-27 | SGEN@2004-01-02 | SGEN | 0.09247 | -15.4% | -1.4201% | -4.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01489 | -92.8% | -1.3809% | -4.4% | yes |
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.05328 | -25.7% | -1.3686% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.28 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **91,373**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
