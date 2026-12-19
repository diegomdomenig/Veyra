# r2_fc31_cfo_resid_10q__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.53** |
| Sharpe, gross, unsmoothed | 1.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.54 / 1.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 25% / 23% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 6.61 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 5.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.77 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.53 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.53 | 1.16 |
| residual Sharpe after momentum and reversal | 1.47 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.54 | 1.17 |
| rank IC x 100 | 0.35 | 0.31 |
| IC t-stat | 6.61 | 5.91 |
| P&L t-stat, gross, unsmoothed | 4.77 | 3.56 |
| Sharpe, gross, best-net half-life | 0.69 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.53 | **1.47** | 0.07 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.53 | 1.47 | 0.07 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.01 | 0.00 | -0.02 | -0.14 | 0.35 | -0.00 | 0.08 | 0.06 | -0.09 | -0.12 | -0.01 | -0.08 | 0.21 | 0.18 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 1.53 | 0.34% | 3.70% | 29.3% |
| 2 | -0.45 | 0.60 | -1.05% | 2.21% | 17.5% |
| 5 | -0.46 | 0.48 | -0.80% | 1.40% | 11.1% |
| 10 | -0.09 | 0.71 | -0.13% | 0.89% | 7.1% |
| 20 | 0.06 | 0.66 | 0.08% | 0.60% | 4.8% |
| 40 | 0.19 | 0.69 | 0.28% | 0.48% | 3.8% |
| 60 | 0.17 | 0.62 | 0.26% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.20 | 0.20 | 0.20 | 0.22 | 0.19 | 0.18 | 0.17 | 0.17 | 0.17 | 0.14 | 0.09 | 0.14 | 0.16 | 0.16 | 0.17 | 0.16 | 0.15 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.78 | 1.20 | 2.78 | 1.20 | 2.37 | 1.93 |
| 2013 | 0.38 | 1.34 | -0.57 | 1.34 | -0.57 | 0.93 | 0.20 |
| 2014 | 0.35 | 1.30 | -0.34 | 1.30 | -0.34 | 0.60 | 0.01 |
| 2015 | 0.36 | 1.85 | 0.14 | 1.85 | 0.14 | 2.12 | 1.49 |
| 2016 | 0.55 | 2.01 | 0.55 | 2.01 | 0.55 | 0.33 | -0.24 |
| 2017 | 0.42 | 3.30 | 1.75 | 3.30 | 1.75 | 0.21 | -0.31 |
| 2018 | 0.37 | 1.67 | 0.16 | 1.67 | 0.16 | 2.57 | 2.02 |
| 2019 | 0.18 | 1.33 | -0.18 | 1.33 | -0.18 | -0.36 | -0.92 |
| 2020 | 0.07 | 0.87 | -0.07 | 0.87 | -0.07 | -1.69 | -2.04 |
| 2021 | 0.44 | 0.30 | -0.94 | 0.30 | -0.94 | 1.71 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.53

- Top 1% of name-days: 24% of the gross P&L (25% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 4.26% against 4.28%).
- Against the market: long side 1.10% a year (Sharpe 0.39), short side 3.15% (Sharpe 1.16; positive = its names lagged the market); long share 26%. Raw: long 8.19%, short -3.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.99% | 1.05 | 0.28 |
| mid | 5% | 0.22% | 0.12 | 0.30 |
| high | 48% | 2.07% | 1.15 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | 0.229% | 5.4% | 171 |
| CTRN@2005-05-18 | CTRN | 0.169% | 3.9% | 591 |
| DDS@2004-01-02 | DDS | 0.160% | 3.7% | 791 |
| HPQ@2004-01-02 | HPQ | 0.149% | 3.5% | 780 |
| AIR@2004-01-02 | AIR | 0.148% | 3.5% | 726 |
| RH@2012-11-02 | RH | 0.130% | 3.0% | 552 |
| JCP@2004-01-02 | JCP | 0.122% | 2.9% | 408 |
| RSC@2004-01-02 | REX | -0.119% | -2.8% | 505 |
| CONN@2004-01-02 | CONN | 0.114% | 2.7% | 503 |
| CMC@2004-01-02 | CMC | -0.112% | -2.6% | 566 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.03055 | 28.6% | -0.8740% | -2.0% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.03658 | -22.4% | 0.8194% | 1.9% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02066 | 38.4% | 0.7928% | 1.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00976 | 81.1% | -0.7917% | -1.9% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.02589 | 27.9% | 0.7220% | 1.7% |  |
| 2021-04-21 | SPAQ@2018-10-02 | FSR | -0.03941 | 17.2% | -0.6767% | -1.6% |  |
| 2013-01-23 | KBH@2004-01-02 | KBH | 0.06913 | 8.9% | 0.6141% | 1.4% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02417 | 24.8% | 0.5996% | 1.4% |  |
| 2021-04-05 | THLD@2005-02-04 | MTEM | -0.02515 | -23.6% | 0.5923% | 1.4% |  |
| 2020-04-08 | GCO@2004-01-02 | GCO | -0.02400 | 23.9% | -0.5725% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.29 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **73,467**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
