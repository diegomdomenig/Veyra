# r2_in25_sell_abnormal_breadth__lr

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -ln((1 + NS) / (1 + b)), a log ratio; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 11% / -21% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.68 |
| residual Sharpe after momentum and reversal | 1.23 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.68 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -1.23 | -1.08 |
| P&L t-stat, gross, unsmoothed | 2.00 | 2.27 |
| Sharpe, gross, best-net half-life | 0.43 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.03 |
| best-net half-life | 5 | 5 |
| style R² | 0.51 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **1.23** | -0.21 | 0.01 | 0.52 |
| unsmoothed (h0) | 0.62 | 1.23 | -0.21 | 0.01 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | -0.21 | 0.03 | 0.03 | 0.02 | -0.68 | -0.03 | -0.27 | -0.13 | 0.26 | 0.27 | 0.27 | 0.22 | -0.25 | 0.51 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.62 | -0.28% | 0.86% | 6.8% |
| 2 | -0.12 | 0.50 | -0.17% | 0.61% | 4.8% |
| 5 | -0.10 | 0.43 | -0.15% | 0.52% | 4.1% |
| 10 | -0.14 | 0.34 | -0.20% | 0.46% | 3.6% |
| 20 | -0.19 | 0.23 | -0.30% | 0.41% | 3.2% |
| 40 | -0.21 | 0.15 | -0.35% | 0.36% | 2.8% |
| 60 | -0.20 | 0.14 | -0.34% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.11 | -0.13 | -0.13 | -0.11 | -0.12 | -0.11 | -0.12 | -0.11 | -0.11 | -0.11 | -0.11 | -0.10 | -0.11 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.45 | -0.60 | 0.45 | -0.60 | 0.26 | -0.44 |
| 2013 | -0.12 | 1.09 | -0.13 | 1.09 | -0.13 | 1.00 | 0.22 |
| 2014 | -0.00 | 0.25 | -0.97 | 0.25 | -0.97 | -0.00 | -0.81 |
| 2015 | -0.37 | -0.92 | -1.72 | -0.92 | -1.72 | -1.05 | -1.58 |
| 2016 | 0.36 | 3.11 | 2.18 | 3.11 | 2.18 | 2.82 | 2.21 |
| 2017 | -0.17 | 0.74 | -0.17 | 0.74 | -0.17 | 0.14 | -0.47 |
| 2018 | -0.30 | 0.56 | -0.43 | 0.56 | -0.43 | 0.55 | -0.11 |
| 2019 | 0.26 | 1.83 | 0.92 | 1.83 | 0.92 | 1.33 | 0.75 |
| 2020 | -0.32 | -0.33 | -0.80 | -0.33 | -0.80 | -0.36 | -0.68 |
| 2021 | 0.01 | 0.94 | 0.13 | 0.94 | 0.13 | 0.92 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 94% of the gross P&L (11% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.82% against 0.83%).
- Against the market: long side 0.67% a year (Sharpe 0.77), short side 0.17% (Sharpe 0.19; positive = its names lagged the market); long share 80%. Raw: long 8.53%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.64% | 0.95 | 0.32 |
| mid | 28% | 0.23% | 0.32 | 0.33 |
| high | -5% | -0.04% | -0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -6.7% | 2285 |
| AVII@2004-01-02 | SRPT | -0.041% | -4.9% | 2328 |
| NVTA@2015-02-12 | NVTA | -0.039% | -4.7% | 819 |
| NVDA@2004-01-02 | NVDA | -0.034% | -4.1% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.031% | -3.8% | 442 |
| OIS@2004-01-02 | OIS | 0.028% | 3.4% | 2075 |
| MED@2004-01-02 | MED | 0.027% | 3.3% | 2517 |
| SAM@2004-01-02 | SAM | -0.026% | -3.2% | 2517 |
| GIII@2004-01-02 | GIII | 0.024% | 2.9% | 2517 |
| RUN@2015-08-05 | RUN | -0.024% | -2.9% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00116 | 199.7% | -0.2323% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1952% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00139 | 103.9% | -0.1444% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00146 | 92.7% | -0.1356% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1311% | 1.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00178 | 65.2% | 0.1158% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00110 | 95.2% | -0.1045% | -1.3% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00170 | 60.8% | 0.1034% | 1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00085 | 120.1% | 0.1024% | 1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00089 | 114.4% | 0.1019% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.15 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **52,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
