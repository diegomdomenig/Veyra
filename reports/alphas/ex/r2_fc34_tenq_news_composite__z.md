# r2_fc34_tenq_news_composite__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 5.28 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 4.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.92 |
| residual Sharpe after momentum and reversal | 1.20 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.89 |
| rank IC x 100 | 0.24 | 0.21 |
| IC t-stat | 5.28 | 4.49 |
| P&L t-stat, gross, unsmoothed | 4.02 | 3.16 |
| Sharpe, gross, best-net half-life | 0.67 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.20** | -0.00 | -0.06 | 0.01 |
| unsmoothed (h0) | 1.14 | 1.20 | -0.00 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.06 | -0.01 | -0.01 | -0.05 | 0.02 | 0.07 | -0.23 | 0.04 | 0.04 | 0.03 | 0.08 | 0.07 | 0.04 | 0.09 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 1.14 | -0.62% | 3.64% | 28.9% |
| 2 | -0.36 | 0.66 | -0.87% | 2.22% | 17.6% |
| 5 | -0.34 | 0.58 | -0.60% | 1.38% | 11.0% |
| 10 | -0.12 | 0.65 | -0.17% | 0.86% | 6.8% |
| 20 | 0.08 | 0.67 | 0.11% | 0.57% | 4.5% |
| 40 | 0.22 | 0.70 | 0.32% | 0.43% | 3.4% |
| 60 | 0.23 | 0.67 | 0.34% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.14 | 0.12 | 0.10 | 0.09 | 0.09 | 0.08 | 0.03 | 0.06 | 0.06 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.06 | 0.06 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.96 | -0.21 | 0.96 | -0.21 | 1.97 | 1.63 |
| 2013 | 0.30 | 1.12 | -0.70 | 1.12 | -0.70 | 1.51 | 0.95 |
| 2014 | 0.15 | 1.09 | -0.27 | 1.09 | -0.27 | 2.09 | 1.56 |
| 2015 | 0.30 | 2.06 | 0.60 | 2.06 | 0.60 | 2.02 | 1.51 |
| 2016 | 0.39 | 1.47 | 0.03 | 1.47 | 0.03 | 0.35 | -0.20 |
| 2017 | 0.47 | 3.48 | 1.92 | 3.48 | 1.92 | -0.15 | -0.59 |
| 2018 | 0.26 | 0.47 | -1.04 | 0.47 | -1.04 | 1.02 | 0.57 |
| 2019 | 0.20 | 1.27 | -0.18 | 1.27 | -0.18 | -0.61 | -1.06 |
| 2020 | -0.00 | 0.18 | -0.74 | 0.18 | -0.74 | -2.13 | -2.50 |
| 2021 | 0.15 | 0.25 | -1.18 | 0.25 | -1.18 | 1.81 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 30% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 3.11% against 3.26%).
- Against the market: long side 1.15% a year (Sharpe 0.42), short side 2.10% (Sharpe 0.78; positive = its names lagged the market); long share 35%. Raw: long 8.60%, short -5.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.96% | 1.04 | 0.26 |
| mid | 0% | 0.01% | 0.00 | 0.29 |
| high | 40% | 1.29% | 0.74 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.235% | 7.2% | 498 |
| RSC@2004-01-02 | REX | -0.210% | -6.4% | 502 |
| BLI@2004-01-02 | BIG | 0.188% | 5.8% | 698 |
| CAMP@2004-01-02 | CAMP | 0.176% | 5.4% | 475 |
| AIR@2004-01-02 | AIR | 0.174% | 5.3% | 654 |
| CMN@2004-01-02 |  | 0.156% | 4.8% | 506 |
| GBX@2004-01-02 | GBX | 0.154% | 4.7% | 474 |
| CPAA@2016-09-15 | SMPL | -0.144% | -4.4% | 148 |
| MU@2004-01-02 | MU | -0.141% | -4.3% | 704 |
| CMC@2004-01-02 | CMC | -0.140% | -4.3% | 528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.11611 | 8.4% | -0.9760% | -3.0% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.03040 | 24.5% | 0.7441% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00470 | 151.2% | 0.7105% | 2.2% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02752 | 24.8% | -0.6829% | -2.1% |  |
| 2017-09-29 | CMTL@2004-01-02 | CMTL | 0.03973 | 16.6% | 0.6587% | 2.0% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.03019 | 21.4% | -0.6461% | -2.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00874 | 71.9% | 0.6285% | 1.9% |  |
| 2014-01-14 | JBL@2004-01-02 | JBL | 0.07076 | 7.8% | 0.5545% | 1.7% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.01247 | 43.7% | 0.5449% | 1.7% |  |
| 2020-04-06 | AIR@2004-01-02 | AIR | -0.03480 | 15.5% | -0.5388% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.15 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **82,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
