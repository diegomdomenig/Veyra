# r2_fq83_knn_peer_value_gap__evrev_small

__evrev outside the 1,000 largest names only (variant d's expected home).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / -37% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 2.05% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / 0.89% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.45 |
| residual Sharpe after momentum and reversal | 0.99 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.53 |
| rank IC x 100 | 0.28 | 0.03 |
| IC t-stat | 1.62 | 0.17 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.62 |
| Sharpe, gross, best-net half-life | 0.80 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.13 |
| best-net half-life | 10 | 0 |
| style R² | 0.56 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.99** | -0.15 | 0.05 | 0.05 |
| unsmoothed (h0) | 0.93 | 0.99 | -0.15 | 0.05 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.13 | -0.31 | -0.12 | -0.09 | -0.04 | -0.16 | -0.09 | -0.21 | 0.04 | 0.27 | 0.55 | 0.47 | 0.54 | -0.20 | 0.56 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.93 | 1.98% | 0.98% | 7.8% |
| 2 | 0.60 | 0.84 | 2.07% | 0.59% | 4.7% |
| 5 | 0.59 | 0.81 | 2.04% | 0.49% | 3.9% |
| 10 | 0.60 | 0.80 | 2.05% | 0.43% | 3.4% |
| 20 | 0.59 | 0.78 | 1.96% | 0.40% | 3.2% |
| 40 | 0.50 | 0.69 | 1.63% | 0.38% | 3.0% |
| 60 | 0.37 | 0.56 | 1.22% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.25 | 0.21 | 0.21 | 0.25 | 0.23 | 0.23 | 0.22 | 0.22 | 0.16 | 0.10 | 0.12 | 0.15 | 0.19 | 0.16 | 0.19 | 0.17 | 0.14 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.28 | 0.59 | 0.23 | 0.59 | 0.23 | 0.74 | 0.54 |
| 2023 | 0.28 | 1.29 | 0.94 | 1.29 | 0.94 | 0.87 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.59% against 3.21%).
- Against the market: long side 2.27% a year (Sharpe 0.61), short side 0.95% (Sharpe 0.23; positive = its names lagged the market); long share 71%. Raw: long 3.19%, short 0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.45% | 0.22 | 0.63 |
| mid | 61% | 1.95% | 0.95 | 0.33 |
| high | 25% | 0.80% | 1.04 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.458% | -14.3% | 389 |
| TMDX@2019-05-02 | TMDX | -0.266% | -8.3% | 501 |
| NVAX@2004-01-02 | NVAX | -0.230% | -7.2% | 372 |
| RYTM@2017-10-05 | RYTM | -0.222% | -6.9% | 376 |
| AEHR@2004-01-02 | AEHR | -0.213% | -6.6% | 501 |
| LPG@2014-05-08 | LPG | -0.205% | -6.4% | 501 |
| BTAI@2018-03-08 | BTAI | 0.200% | 6.2% | 106 |
| ARCT@2017-11-16 | ARCT | 0.199% | 6.2% | 501 |
| INSW@2016-12-01 | INSW | -0.183% | -5.7% | 501 |
| NGM@2019-04-04 | NGM | 0.183% | 5.7% | 291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00280 | 198.9% | -0.5575% | -8.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00374 | 93.9% | 0.3508% | 5.5% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00440 | -63.8% | 0.2812% | 4.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00105 | 259.7% | -0.2733% | -4.3% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00336 | 69.4% | 0.2337% | 3.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00192 | 118.4% | -0.2267% | -3.6% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00207 | 109.2% | -0.2261% | -3.5% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00477 | -44.9% | -0.2142% | -3.4% |  |
| 2023-08-14 | BTAI@2018-03-08 | BTAI | -0.00509 | -41.5% | 0.2113% | 3.3% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00458 | -44.2% | 0.2026% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.55 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **6,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
