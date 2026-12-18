# r2_in25_sell_abnormal_breadth__nv

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; every sale except withholding-linked ones (VLINK), 10b5-1 plans and exercise-linked sales included (variant e); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 11% / -12% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.95 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 14% |
| event IC (scored names only), mean / t-stat | -0.0022 / -2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.59 |
| residual Sharpe after momentum and reversal | 1.47 | 1.33 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.56 |
| rank IC x 100 | -0.17 | -0.16 |
| IC t-stat | -1.95 | -1.52 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.99 |
| Sharpe, gross, best-net half-life | 0.34 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.13 |
| best-net half-life | 5 | 5 |
| style R² | 0.71 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **1.47** | -0.34 | 0.02 | 0.72 |
| unsmoothed (h0) | 0.49 | 1.47 | -0.34 | 0.02 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.11 | -0.22 | 0.04 | 0.03 | 0.04 | -0.82 | -0.02 | -0.33 | -0.14 | 0.29 | 0.30 | 0.29 | 0.26 | -0.26 | 0.71 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.49 | -0.28% | 0.93% | 7.4% |
| 2 | -0.08 | 0.39 | -0.14% | 0.61% | 4.9% |
| 5 | -0.06 | 0.34 | -0.12% | 0.50% | 4.0% |
| 10 | -0.08 | 0.28 | -0.15% | 0.44% | 3.5% |
| 20 | -0.11 | 0.21 | -0.22% | 0.39% | 3.1% |
| 40 | -0.13 | 0.14 | -0.28% | 0.34% | 2.7% |
| 60 | -0.15 | 0.10 | -0.34% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.21 | -0.23 | -0.22 | -0.22 | -0.23 | -0.23 | -0.22 | -0.21 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.23 | -0.23 | -0.23 | -0.24 | -0.25 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.98 | 0.16 | 0.98 | 0.16 | 0.80 | 0.28 |
| 2013 | -0.17 | 0.55 | -0.39 | 0.55 | -0.39 | 0.33 | -0.25 |
| 2014 | 0.07 | 0.63 | -0.39 | 0.63 | -0.39 | 0.41 | -0.21 |
| 2015 | -0.61 | -0.66 | -1.27 | -0.66 | -1.27 | -0.76 | -1.13 |
| 2016 | 0.37 | 2.49 | 1.67 | 2.49 | 1.67 | 2.38 | 1.88 |
| 2017 | -0.29 | 0.38 | -0.37 | 0.38 | -0.37 | -0.05 | -0.51 |
| 2018 | -0.48 | -0.39 | -1.15 | -0.39 | -1.15 | -0.57 | -1.04 |
| 2019 | 0.02 | 1.46 | 0.80 | 1.46 | 0.80 | 1.27 | 0.87 |
| 2020 | -0.64 | -0.27 | -0.64 | -0.27 | -0.64 | -0.35 | -0.59 |
| 2021 | 0.15 | 1.14 | 0.51 | 1.14 | 0.51 | 1.03 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 94% of the gross P&L (11% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.83% against 0.89%).
- Against the market: long side 0.70% a year (Sharpe 0.76), short side 0.22% (Sharpe 0.19; positive = its names lagged the market); long share 76%. Raw: long 8.55%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.56% | 0.77 | 0.31 |
| mid | 9% | 0.08% | 0.09 | 0.33 |
| high | 29% | 0.25% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.034% | 3.8% | 1505 |
| DXCM@2005-04-14 | DXCM | -0.033% | -3.7% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.031% | -3.5% | 2517 |
| OIS@2004-01-02 | OIS | 0.030% | 3.4% | 2075 |
| NVTA@2015-02-12 | NVTA | -0.028% | -3.2% | 819 |
| GME@2004-01-02 | GME | -0.028% | -3.1% | 2285 |
| TEN@2004-01-02 | TEN | -0.026% | -3.0% | 2181 |
| FLGT@2016-09-29 | FLGT | -0.026% | -2.9% | 442 |
| TLRY@2018-07-19 | TLRY | -0.025% | -2.8% | 293 |
| HMSY@2004-01-02 |  | 0.025% | 2.8% | 2348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2263% | 2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00140 | 140.1% | -0.1960% | -2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1572% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00113 | 130.0% | 0.1466% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1442% | -1.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00112 | 120.1% | 0.1345% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1226% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1203% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1200% | -1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00114 | 101.1% | -0.1152% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.33 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **51,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
