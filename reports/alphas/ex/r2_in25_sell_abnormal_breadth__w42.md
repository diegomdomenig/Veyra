# r2_in25_sell_abnormal_breadth__w42

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 42 sessions (window plateau).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 11% / 4% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.46 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.64 |
| residual Sharpe after momentum and reversal | 1.07 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.66 |
| rank IC x 100 | -0.08 | -0.07 |
| IC t-stat | -1.46 | -1.15 |
| P&L t-stat, gross, unsmoothed | 1.96 | 2.11 |
| Sharpe, gross, best-net half-life | 0.14 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **1.07** | -0.16 | 0.00 | 0.40 |
| unsmoothed (h0) | 0.60 | 1.07 | -0.16 | 0.00 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.07 | -0.23 | 0.03 | 0.02 | -0.00 | -0.71 | 0.01 | -0.36 | -0.08 | 0.29 | 0.30 | 0.28 | 0.26 | -0.29 | 0.55 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.60 | -0.78% | 1.23% | 9.8% |
| 2 | -0.47 | 0.45 | -0.57% | 0.86% | 6.8% |
| 5 | -0.36 | 0.40 | -0.45% | 0.71% | 5.6% |
| 10 | -0.28 | 0.35 | -0.37% | 0.60% | 4.8% |
| 20 | -0.25 | 0.26 | -0.36% | 0.49% | 3.9% |
| 40 | -0.24 | 0.17 | -0.39% | 0.41% | 3.2% |
| 60 | -0.23 | 0.14 | -0.39% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.12 | -0.14 | -0.13 | -0.11 | -0.12 | -0.12 | -0.12 | -0.12 | -0.14 | -0.11 | -0.10 | -0.10 | -0.10 | -0.09 | -0.09 | -0.08 | -0.09 | -0.09 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.28 | -0.14 | 1.28 | -0.14 | -0.87 | -1.35 |
| 2013 | -0.06 | 0.64 | -1.02 | 0.64 | -1.02 | 0.55 | 0.03 |
| 2014 | -0.05 | 0.21 | -1.68 | 0.21 | -1.68 | -0.10 | -0.67 |
| 2015 | -0.40 | -1.72 | -3.03 | -1.72 | -3.03 | -1.11 | -1.47 |
| 2016 | 0.17 | 1.43 | -0.04 | 1.43 | -0.04 | 2.07 | 1.70 |
| 2017 | -0.26 | 0.43 | -0.97 | 0.43 | -0.97 | -0.52 | -0.94 |
| 2018 | -0.24 | 1.28 | -0.19 | 1.28 | -0.19 | 0.52 | 0.06 |
| 2019 | 0.37 | 2.77 | 1.41 | 2.77 | 1.41 | 1.22 | 0.82 |
| 2020 | -0.26 | -0.27 | -1.04 | -0.27 | -1.04 | -0.46 | -0.70 |
| 2021 | -0.09 | 0.97 | -0.19 | 0.97 | -0.19 | 0.53 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 120% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.71% against 0.70%).
- Against the market: long side 0.69% a year (Sharpe 0.77), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 8.55%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.40% | 0.65 | 0.31 |
| mid | 39% | 0.27% | 0.41 | 0.32 |
| high | 4% | 0.02% | 0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -7.4% | 2285 |
| AVII@2004-01-02 | SRPT | -0.048% | -6.9% | 2328 |
| CD@2004-01-02 | CAR | 0.043% | 6.1% | 2517 |
| GIII@2004-01-02 | GIII | 0.032% | 4.6% | 2517 |
| MED@2004-01-02 | MED | 0.029% | 4.2% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.028% | -4.1% | 442 |
| FOSL@2004-01-02 | FOSL | 0.028% | 4.0% | 2053 |
| SNHY@2004-01-02 | HLIO | 0.027% | 3.9% | 2517 |
| UFPI@2004-01-02 | UFPI | 0.027% | 3.8% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.027% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00112 | 199.7% | -0.2243% | -3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00161 | 134.8% | -0.2165% | -3.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00157 | 92.7% | -0.1457% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00129 | 103.9% | -0.1345% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00088 | 151.2% | 0.1333% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00075 | 168.1% | 0.1253% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00103 | 120.1% | 0.1235% | 1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00123 | 95.2% | -0.1167% | -1.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00159 | 67.9% | -0.1082% | -1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00116 | 87.7% | 0.1019% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.15 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **53,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
