# r2_in25_sell_abnormal_breadth

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.21 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 11% / -15% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.67 |
| residual Sharpe after momentum and reversal | 1.21 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.67 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -1.27 | -1.15 |
| P&L t-stat, gross, unsmoothed | 1.96 | 2.21 |
| Sharpe, gross, best-net half-life | 0.42 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.00 |
| best-net half-life | 5 | 5 |
| style R² | 0.51 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **1.21** | -0.21 | 0.01 | 0.51 |
| unsmoothed (h0) | 0.60 | 1.21 | -0.21 | 0.01 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | -0.21 | 0.03 | 0.03 | 0.02 | -0.68 | -0.04 | -0.27 | -0.13 | 0.26 | 0.27 | 0.27 | 0.22 | -0.24 | 0.51 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.60 | -0.31% | 0.86% | 6.8% |
| 2 | -0.14 | 0.49 | -0.19% | 0.61% | 4.8% |
| 5 | -0.12 | 0.42 | -0.17% | 0.51% | 4.1% |
| 10 | -0.15 | 0.34 | -0.22% | 0.46% | 3.6% |
| 20 | -0.20 | 0.23 | -0.31% | 0.41% | 3.2% |
| 40 | -0.21 | 0.16 | -0.35% | 0.36% | 2.8% |
| 60 | -0.20 | 0.14 | -0.34% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.11 | -0.13 | -0.13 | -0.11 | -0.12 | -0.11 | -0.11 | -0.11 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.12 | -0.12 | -0.13 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.33 | -0.73 | 0.33 | -0.73 | 0.21 | -0.50 |
| 2013 | -0.11 | 1.22 | -0.01 | 1.22 | -0.01 | 1.06 | 0.27 |
| 2014 | -0.03 | 0.15 | -1.09 | 0.15 | -1.09 | -0.05 | -0.86 |
| 2015 | -0.37 | -0.93 | -1.75 | -0.93 | -1.75 | -1.07 | -1.61 |
| 2016 | 0.37 | 3.08 | 2.12 | 3.08 | 2.12 | 2.77 | 2.16 |
| 2017 | -0.17 | 0.74 | -0.18 | 0.74 | -0.18 | 0.14 | -0.47 |
| 2018 | -0.31 | 0.53 | -0.48 | 0.53 | -0.48 | 0.55 | -0.11 |
| 2019 | 0.27 | 1.83 | 0.91 | 1.83 | 0.91 | 1.35 | 0.76 |
| 2020 | -0.33 | -0.31 | -0.79 | -0.31 | -0.79 | -0.37 | -0.70 |
| 2021 | 0.01 | 0.94 | 0.13 | 0.94 | 0.13 | 0.91 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 94% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.80% against 0.80%).
- Against the market: long side 0.66% a year (Sharpe 0.76), short side 0.16% (Sharpe 0.18; positive = its names lagged the market); long share 81%. Raw: long 8.52%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.60% | 0.91 | 0.31 |
| mid | 26% | 0.21% | 0.30 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -6.9% | 2285 |
| NVTA@2015-02-12 | NVTA | -0.041% | -5.1% | 819 |
| AVII@2004-01-02 | SRPT | -0.038% | -4.8% | 2328 |
| NVDA@2004-01-02 | NVDA | -0.032% | -4.0% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.031% | -3.8% | 442 |
| OIS@2004-01-02 | OIS | 0.028% | 3.5% | 2075 |
| MED@2004-01-02 | MED | 0.027% | 3.3% | 2517 |
| SAM@2004-01-02 | SAM | -0.027% | -3.3% | 2517 |
| GIII@2004-01-02 | GIII | 0.025% | 3.1% | 2517 |
| CD@2004-01-02 | CAR | 0.024% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00108 | 199.7% | -0.2162% | -2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00143 | 134.8% | -0.1925% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00138 | 103.9% | -0.1431% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00144 | 92.7% | -0.1338% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00084 | 151.2% | 0.1264% | 1.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00178 | 65.2% | 0.1157% | 1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00117 | 92.6% | -0.1086% | -1.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00170 | 60.8% | 0.1036% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00090 | 114.4% | 0.1035% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00108 | 95.2% | -0.1031% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.17 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **51,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
