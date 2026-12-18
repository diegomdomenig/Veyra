# r2_in25_sell_abnormal_breadth__past_w21_q

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 63 from 63 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least two years of them); score -(NS - b) / sqrt(b + 1); W = 21 sessions (windows a quarter apart only).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 163% / 11% / -2% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.53 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / -0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.44 |
| residual Sharpe after momentum and reversal | 0.73 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.55 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.25 | 0.30 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.39 |
| Sharpe, gross, best-net half-life | 0.25 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.73** | -0.10 | 0.01 | 0.19 |
| unsmoothed (h0) | 0.54 | 0.73 | -0.10 | 0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.27 | 0.10 | -0.01 | -0.06 | -0.56 | 0.06 | -0.19 | -0.06 | 0.22 | 0.21 | 0.29 | 0.21 | -0.22 | 0.38 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.54 | -1.59% | 1.89% | 15.0% |
| 2 | -1.07 | 0.39 | -1.15% | 1.32% | 10.4% |
| 5 | -0.77 | 0.42 | -0.86% | 1.08% | 8.6% |
| 10 | -0.51 | 0.43 | -0.60% | 0.87% | 6.9% |
| 20 | -0.31 | 0.39 | -0.40% | 0.66% | 5.2% |
| 40 | -0.24 | 0.29 | -0.33% | 0.49% | 3.9% |
| 60 | -0.21 | 0.25 | -0.30% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.07 | -0.06 | -0.05 | -0.03 | -0.03 | -0.02 | 0.00 | 0.01 | -0.01 | -0.01 | -0.00 | -0.01 | -0.01 | 0.03 | 0.04 | 0.04 | 0.03 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.28 | -2.54 | -0.28 | -2.54 | -1.06 | -1.56 |
| 2013 | -0.23 | -1.50 | -4.40 | -1.50 | -4.40 | -0.52 | -1.16 |
| 2014 | 0.05 | 0.66 | -2.14 | 0.66 | -2.14 | 0.30 | -0.31 |
| 2015 | -0.07 | 0.91 | -1.31 | 0.91 | -1.31 | -0.76 | -1.20 |
| 2016 | 0.15 | 2.32 | -0.10 | 2.32 | -0.10 | 2.44 | 1.98 |
| 2017 | -0.10 | 0.72 | -1.73 | 0.72 | -1.73 | 0.12 | -0.47 |
| 2018 | -0.26 | 0.61 | -1.77 | 0.61 | -1.77 | 0.54 | -0.02 |
| 2019 | 0.39 | 2.16 | -0.14 | 2.16 | -0.14 | 1.45 | 0.93 |
| 2020 | -0.27 | -0.49 | -1.68 | -0.49 | -1.68 | -0.47 | -0.78 |
| 2021 | 0.17 | 1.07 | -0.89 | 1.07 | -0.89 | 0.90 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: 163% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.65% against 0.56%).
- Against the market: long side 0.42% a year (Sharpe 0.51), short side 0.14% (Sharpe 0.19; positive = its names lagged the market); long share 75%. Raw: long 8.29%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.24% | 0.39 | 0.32 |
| mid | 37% | 0.20% | 0.32 | 0.32 |
| high | 21% | 0.11% | 0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -9.8% | 2285 |
| MOH@2004-01-02 | MOH | 0.039% | 6.9% | 2517 |
| CD@2004-01-02 | CAR | 0.032% | 5.8% | 2517 |
| CACC@2004-01-02 | CACC | 0.030% | 5.4% | 2142 |
| BLDw@2015-06-17 | BLD | -0.029% | -5.3% | 1124 |
| NVTA@2015-02-12 | NVTA | -0.029% | -5.2% | 819 |
| MGG@2004-01-02 | MGM | 0.029% | 5.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.028% | -5.0% | 2328 |
| NFLX@2004-01-02 | NFLX | -0.027% | -4.9% | 2517 |
| NFX@2004-01-02 |  | 0.026% | 4.7% | 1801 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00247 | 134.8% | -0.3332% | -6.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00246 | 92.7% | -0.2278% | -4.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00114 | 199.7% | -0.2274% | -4.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00233 | 67.9% | -0.1583% | -2.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00218 | -60.0% | 0.1310% | 2.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00222 | 51.1% | -0.1132% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00074 | 151.2% | 0.1116% | 2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00117 | 95.2% | -0.1111% | -2.0% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00245 | -44.3% | 0.1087% | 2.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00150 | 65.2% | 0.0979% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.05 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **54,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
