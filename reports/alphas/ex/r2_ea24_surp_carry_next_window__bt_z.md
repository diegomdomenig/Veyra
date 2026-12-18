# r2_ea24_surp_carry_next_window__bt_z

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; Bernard & Thomas's lag pattern of the seasonal surprise (GE + 0.55 GE_1 + 0.2 GE_2 - 0.7 GE_3 over the GE std) in W(3), z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.41 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.58 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 31% / 46% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 12.7% |
| cost-model cost a year | 6.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.33 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | 0.10 |
| residual Sharpe after momentum and reversal | 0.41 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.35 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 2.47 | 2.73 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.30 |
| Sharpe, gross, best-net half-life | 0.58 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.05 |
| best-net half-life | 5 | 5 |
| style R² | 0.15 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.58 | **0.41** | 0.28 | 0.07 | 0.14 |
| unsmoothed (h0) | 0.07 | -0.04 | 0.21 | 0.24 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.00 | 0.00 | 0.00 | -0.02 | 0.30 | -0.10 | 0.10 | 0.13 | -0.14 | -0.17 | -0.02 | -0.08 | 0.16 | 0.15 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.07 | -4.84% | 5.37% | 42.6% |
| 2 | -0.17 | 0.27 | -1.09% | 2.71% | 21.5% |
| 5 | 0.07 | 0.58 | 0.23% | 1.60% | 12.7% |
| 10 | -0.14 | 0.34 | -0.34% | 1.00% | 8.0% |
| 20 | -0.09 | 0.27 | -0.19% | 0.60% | 4.7% |
| 40 | -0.11 | 0.18 | -0.24% | 0.44% | 3.5% |
| 60 | -0.09 | 0.19 | -0.19% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.12 | 0.03 | 0.03 | 0.05 | 0.09 | 0.05 | 0.04 | 0.12 | 0.07 | 0.06 | 0.13 | 0.10 | 0.11 | 0.08 | 0.09 | 0.02 | 0.03 | 0.09 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.47 | 0.29 | 0.04 | 1.07 | 0.68 | 0.29 | 0.04 |
| 2014 | 0.15 | 1.40 | 0.80 | 0.71 | -0.13 | 1.40 | 0.80 |
| 2015 | 0.38 | 1.57 | 0.90 | 0.89 | 0.17 | 1.57 | 0.90 |
| 2016 | 0.08 | -2.82 | -3.43 | -2.10 | -2.73 | -2.82 | -3.43 |
| 2017 | 0.38 | 1.46 | 0.63 | -0.20 | -0.88 | 1.46 | 0.63 |
| 2018 | -0.10 | 0.96 | 0.41 | 0.38 | -0.20 | 0.96 | 0.41 |
| 2019 | 0.23 | 1.99 | 1.48 | 1.55 | 1.08 | 1.99 | 1.48 |
| 2020 | 0.02 | 0.03 | -0.37 | -0.88 | -1.48 | 0.03 | -0.37 |
| 2021 | 0.18 | 1.19 | 0.50 | 0.12 | -0.59 | 1.19 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.58

- Top 1% of name-days: 64% of the gross P&L (31% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.94% against 2.02%).
- Against the market: long side 1.62% a year (Sharpe 0.61), short side 0.36% (Sharpe 0.12; positive = its names lagged the market); long share 82%. Raw: long 7.28%, short -5.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.59% | 0.29 | 0.23 |
| mid | 36% | 0.73% | 0.35 | 0.23 |
| high | 35% | 0.70% | 0.34 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAMP@2004-01-02 | CAMP | 0.233% | 11.5% | 502 |
| LE@2014-04-07 | LE | 0.155% | 7.7% | 714 |
| MKC@2004-01-02 | MKC | 0.143% | 7.1% | 877 |
| GES@2004-01-02 | GES | 0.142% | 7.0% | 746 |
| RAD@2004-01-02 | RAD | 0.135% | 6.7% | 287 |
| TDSC@2004-01-02 | DDD | -0.132% | -6.6% | 904 |
| KBH@2004-01-02 | KBH | -0.132% | -6.5% | 381 |
| SWKS@2004-01-02 | SWKS | 0.130% | 6.4% | 1406 |
| SIG@2004-11-16 | SIG | 0.125% | 6.2% | 950 |
| JBL@2004-01-02 | JBL | 0.122% | 6.0% | 672 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-28 | MKC@2004-01-02 | MKC | 0.15599 | 8.4% | 1.3106% | 6.5% |  |
| 2019-09-25 | CAMP@2004-01-02 | CAMP | -0.17364 | 6.8% | -1.1817% | -5.9% |  |
| 2014-06-26 | BKS@2004-01-02 | BKS | 0.14296 | 7.5% | 1.0764% | 5.3% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.02388 | 42.1% | -1.0049% | -5.0% |  |
| 2019-09-25 | JBL@2004-01-02 | JBL | 0.12708 | 7.9% | 0.9981% | 5.0% |  |
| 2019-10-02 | CAMP@2004-01-02 | CAMP | -0.15552 | -6.1% | 0.9426% | 4.7% |  |
| 2018-06-29 | KBH@2004-01-02 | KBH | -0.11946 | 7.3% | -0.8755% | -4.3% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | -0.03060 | 28.0% | -0.8564% | -4.3% |  |
| 2019-09-30 | THO@2004-01-02 | THO | -0.05395 | 15.8% | -0.8514% | -4.2% |  |
| 2019-10-01 | CAMP@2004-01-02 | CAMP | -0.14767 | -5.5% | 0.8075% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -248% of the gross P&L (33% of the absolute contributions); top 10 names: 137%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.22% against 0.66%).
- Against the market: long side 1.58% a year (Sharpe 0.20), short side -0.94% (Sharpe -0.12; positive = its names lagged the market); long share 249%. Raw: long 7.02%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -133% | -0.88% | -0.12 | 0.17 |
| mid | 198% | 1.31% | 0.18 | 0.17 |
| high | 35% | 0.23% | 0.05 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 1.349% | 203.6% | 94 |
| BGG@2004-01-02 | BGG | 0.620% | 93.7% | 111 |
| MW@2004-01-02 | TLRD | -0.619% | -93.5% | 46 |
| GCO@2004-01-02 | GCO | 0.585% | 88.3% | 95 |
| CONN@2004-01-02 | CONN | -0.552% | -83.2% | 42 |
| AIR@2004-01-02 | AIR | -0.526% | -79.3% | 55 |
| HOME@2016-08-04 | HOME | 0.508% | 76.7% | 35 |
| EXPR@2010-05-13 | EXPR | 0.492% | 74.2% | 72 |
| MOV@2004-01-02 | MOV | -0.482% | -72.8% | 74 |
| JWN@2004-01-02 | JWN | -0.466% | -70.4% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.07598 | 124.5% | 9.4583% | 142.9% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.12920 | -44.5% | 5.7492% | 86.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.09327 | -57.2% | 5.3319% | 80.6% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.14591 | -33.4% | -4.8755% | -73.7% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.12175 | 36.4% | -4.4368% | -67.1% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.11660 | -32.8% | -3.8285% | -57.9% |  |
| 2021-12-09 | CIEN@2004-01-02 | CIEN | -0.23899 | 15.6% | -3.7386% | -56.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.08387 | 42.1% | -3.5290% | -53.3% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.09125 | -33.8% | 3.0832% | 46.6% |  |
| 2017-06-01 | EXPR@2010-05-13 | EXPR | -0.15564 | -19.2% | 2.9885% | 45.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.14 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **61,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
