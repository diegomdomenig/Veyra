# r2_sh13_long_seller_selloff_rebound__win_lowa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3: among the top fifth of RR_3 / sigma only, score max(-A, 0) (mirror: is low shorting worth more after a fall than after a rise?; gated).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 58% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.26 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.07 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.74 |
| residual Sharpe after momentum and reversal | 0.73 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.73 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.83 | 0.72 |
| P&L t-stat, gross, unsmoothed | 2.20 | 2.37 |
| Sharpe, gross, best-net half-life | -0.11 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.73** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.73 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | 0.02 | -0.01 | 0.02 | 0.09 | -0.07 | -0.11 | -0.20 | 0.15 | 0.05 | 0.05 | 0.02 | 0.08 | -0.01 | 0.13 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.26 | 0.68 | -14.62% | 15.73% | 124.8% |
| 2 | -4.44 | 0.17 | -6.38% | 6.37% | 50.5% |
| 5 | -2.88 | 0.04 | -3.68% | 3.47% | 27.6% |
| 10 | -1.96 | 0.03 | -2.41% | 2.19% | 17.4% |
| 20 | -1.41 | -0.04 | -1.75% | 1.46% | 11.6% |
| 40 | -1.07 | -0.07 | -1.38% | 1.05% | 8.3% |
| 60 | -0.96 | -0.11 | -1.30% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.05 | -0.08 | -0.11 | -0.06 | -0.07 | -0.02 | -0.05 | -0.02 | -0.04 | -0.08 | -0.07 | 0.00 | -0.04 | -0.05 | -0.06 | 0.00 | 0.01 | -0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.65 | -10.48 | -0.65 | -10.48 | 0.74 | -0.30 |
| 2013 | 0.10 | -0.38 | -9.79 | -0.38 | -9.79 | 0.51 | -0.61 |
| 2014 | 0.17 | 1.24 | -8.18 | 1.24 | -8.18 | -0.00 | -0.88 |
| 2015 | 0.19 | 2.22 | -6.34 | 2.22 | -6.34 | -0.93 | -1.84 |
| 2016 | 0.03 | 1.37 | -6.70 | 1.37 | -6.70 | 0.39 | -0.60 |
| 2017 | 0.09 | 1.53 | -7.59 | 1.53 | -7.59 | -2.13 | -3.18 |
| 2018 | -0.06 | 0.37 | -8.18 | 0.37 | -8.18 | -0.36 | -1.29 |
| 2019 | -0.21 | -0.42 | -8.30 | -0.42 | -8.30 | -1.65 | -2.55 |
| 2020 | 0.13 | 1.31 | -4.08 | 1.31 | -4.08 | 0.34 | -0.26 |
| 2021 | -0.01 | -0.02 | -6.87 | -0.02 | -6.87 | 1.06 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.31% against 1.36%).
- Against the market: long side -1.09% a year (Sharpe -0.33), short side 2.45% (Sharpe 0.78; positive = its names lagged the market); long share -80%. Raw: long 6.79%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.33% | 0.24 | 0.33 |
| mid | 35% | 0.47% | 0.34 | 0.34 |
| high | 41% | 0.56% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 |  | 0.069% | 5.1% | 136 |
| SGMO@2004-01-02 | SGMO | 0.067% | 5.0% | 346 |
| RVNC@2014-02-06 | RVNC | 0.063% | 4.6% | 315 |
| FLGT@2016-09-29 | FLGT | -0.062% | -4.6% | 126 |
| MGNX@2013-10-10 | MGNX | -0.062% | -4.6% | 289 |
| ONNN@2004-01-02 | ON | 0.060% | 4.4% | 453 |
| SA@2004-04-20 | SA | 0.059% | 4.3% | 582 |
| AGIO@2013-07-24 | AGIO | 0.058% | 4.3% | 391 |
| FSLR@2006-11-17 | FSLR | -0.057% | -4.2% | 499 |
| ARNA@2004-01-02 | ARNA | 0.055% | 4.1% | 329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00449 | 112.4% | 0.5049% | 3.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00157 | 281.1% | -0.4420% | -3.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00459 | 85.3% | 0.3914% | 2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00380 | 92.7% | 0.3527% | 2.6% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00542 | 60.2% | 0.3265% | 2.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00623 | -51.9% | -0.3231% | -2.4% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00368 | 83.9% | 0.3091% | 2.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00349 | 83.0% | 0.2898% | 2.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00317 | 85.8% | -0.2721% | -2.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00375 | 71.9% | -0.2699% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.18 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **42,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
