# r2_xs11_uncovered_filing__base

Base of (i): every hard non-earnings 8-K, covered or not; z0 decayed over 15 sessions from t0+2.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 104% / 17% / 44% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.02 |
| residual Sharpe after momentum and reversal | 0.39 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.43 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.84 | -1.40 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.07 |
| Sharpe, gross, best-net half-life | 0.44 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.39** | 0.12 | -0.03 | 0.14 |
| unsmoothed (h0) | 0.20 | 0.48 | -0.00 | -0.25 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.22 | -0.07 | 0.07 | -0.05 | -0.13 | 0.32 | 0.07 | 0.08 | 0.22 | -0.11 | -0.12 | -0.07 | -0.10 | 0.10 | 0.19 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.20 | -3.70% | 4.04% | 32.0% |
| 2 | -0.76 | 0.32 | -1.94% | 2.52% | 20.0% |
| 5 | -0.62 | 0.30 | -1.37% | 1.77% | 14.0% |
| 10 | -0.48 | 0.30 | -0.92% | 1.25% | 9.9% |
| 20 | -0.32 | 0.35 | -0.53% | 0.86% | 6.8% |
| 40 | -0.16 | 0.41 | -0.24% | 0.62% | 4.9% |
| 60 | -0.09 | 0.44 | -0.13% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.03 | 0.03 | -0.01 | 0.03 | 0.06 | 0.07 | 0.10 | 0.08 | 0.10 | 0.04 | 0.05 | 0.07 | 0.07 | 0.08 | 0.05 | 0.09 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.27 | -0.29 | -0.49 | -2.20 | 0.27 | -0.29 |
| 2013 | -0.21 | -0.53 | -1.23 | -1.66 | -3.77 | -0.53 | -1.23 |
| 2014 | -0.11 | 0.66 | -0.01 | 0.86 | -0.95 | 0.66 | -0.01 |
| 2015 | 0.09 | 1.95 | 1.42 | 0.05 | -1.68 | 1.95 | 1.42 |
| 2016 | 0.08 | 0.46 | -0.10 | 1.94 | 0.39 | 0.46 | -0.10 |
| 2017 | -0.22 | 1.76 | 1.21 | -0.75 | -2.32 | 1.76 | 1.21 |
| 2018 | 0.10 | 1.77 | 1.20 | -0.33 | -1.88 | 1.77 | 1.20 |
| 2019 | 0.10 | -1.44 | -1.95 | -0.14 | -1.64 | -1.44 | -1.95 |
| 2020 | -0.11 | -0.34 | -0.74 | 0.76 | -0.15 | -0.34 | -0.74 |
| 2021 | 0.02 | 0.35 | -0.14 | 0.86 | -0.54 | 0.35 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 104% of the gross P&L (17% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.51% against 0.65%).
- Against the market: long side 0.13% a year (Sharpe 0.12), short side 0.55% (Sharpe 0.47; positive = its names lagged the market); long share 19%. Raw: long 7.95%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.46% | 0.48 | 0.31 |
| mid | 59% | 0.38% | 0.42 | 0.34 |
| high | -30% | -0.20% | -0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | 0.072% | 11.1% | 568 |
| IMMU@2004-01-02 |  | 0.069% | 10.6% | 926 |
| BCEI@2011-12-15 |  | 0.069% | 10.6% | 1493 |
| BYND@2019-05-02 | BYND | 0.065% | 10.0% | 421 |
| NVAX@2004-01-02 | NVAX | 0.065% | 9.9% | 786 |
| BLCM@2014-12-18 | BLCM | 0.055% | 8.4% | 714 |
| WLL@2004-01-02 | WLL | -0.054% | -8.2% | 1971 |
| GPAC@2015-10-29 | PRPL | -0.052% | -7.9% | 441 |
| PACB@2010-10-27 | PACB | -0.051% | -7.9% | 707 |
| STRP@2013-08-01 |  | 0.051% | 7.8% | 425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.01496 | 26.0% | 0.3890% | 6.0% |  |
| 2016-11-03 | GBT@2015-08-12 | GBT | 0.02230 | -14.2% | -0.3159% | -4.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00415 | 74.6% | -0.3095% | -4.8% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00580 | -50.3% | 0.2919% | 4.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00183 | 151.2% | 0.2760% | 4.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00342 | -75.9% | 0.2596% | 4.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00542 | 47.2% | -0.2557% | -3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2399% | 3.7% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00314 | -71.8% | 0.2252% | 3.5% |  |
| 2016-11-04 | GBT@2015-08-12 | GBT | 0.02174 | 10.2% | 0.2224% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 214% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.59% against 0.59%).
- Against the market: long side -0.73% a year (Sharpe -0.36), short side 1.29% (Sharpe 0.57; positive = its names lagged the market); long share -131%. Raw: long 7.10%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.48% | 0.27 | 0.30 |
| mid | 17% | 0.10% | 0.06 | 0.33 |
| high | 1% | 0.01% | 0.00 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.154% | -26.1% | 313 |
| VVUS@2004-01-02 | VVUS | 0.130% | 22.1% | 300 |
| NVAX@2004-01-02 | NVAX | 0.120% | 20.4% | 337 |
| RETA@2016-05-26 | RETA | 0.114% | 19.3% | 227 |
| RVNC@2014-02-06 | RVNC | -0.108% | -18.3% | 479 |
| CWEI@2004-01-02 | CWEI | 0.107% | 18.2% | 246 |
| OAS@2010-06-17 | OAS | -0.107% | -18.2% | 511 |
| VIR@2019-10-11 | VIR | 0.106% | 17.9% | 65 |
| NABI@2004-01-02 | VXRT | -0.102% | -17.3% | 133 |
| AAVL@2014-07-31 | ADVM | -0.096% | -16.3% | 299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00941 | 172.2% | -1.6211% | -27.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01160 | 77.5% | 0.8996% | 15.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01100 | 74.6% | -0.8203% | -14.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01272 | 57.0% | 0.7251% | 12.3% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01229 | -57.8% | -0.7103% | -12.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00627 | 87.7% | -0.5499% | -9.4% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00863 | -63.6% | -0.5492% | -9.3% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01130 | -48.4% | 0.5472% | 9.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00636 | 74.3% | 0.4728% | 8.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01061 | -44.4% | -0.4713% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.05 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **15,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
