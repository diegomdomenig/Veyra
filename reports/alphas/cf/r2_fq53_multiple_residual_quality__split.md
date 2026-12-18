# r2_fq53_multiple_residual_quality__split

As the main score fitted separately in the 1,000 largest names and the rest by previous-close market cap (variant d).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 10% / 7% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.68% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 1.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.98 |
| residual Sharpe after momentum and reversal | 0.95 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.96 |
| rank IC x 100 | 0.25 | 0.11 |
| IC t-stat | 0.76 | 0.31 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.23 |
| Sharpe, gross, best-net half-life | 0.91 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.69 |
| best-net half-life | 0 | 0 |
| style R² | 0.66 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.95** | -0.09 | 0.06 | 0.04 |
| unsmoothed (h0) | 0.91 | 0.95 | -0.09 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | -0.06 | -0.32 | -0.15 | -0.21 | 0.11 | -0.15 | -0.12 | -0.19 | 0.03 | 0.39 | 0.56 | 0.51 | 0.55 | -0.18 | 0.66 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.91 | 1.68% | 0.66% | 5.3% |
| 2 | 0.58 | 0.81 | 1.66% | 0.43% | 3.4% |
| 5 | 0.55 | 0.76 | 1.58% | 0.37% | 2.9% |
| 10 | 0.52 | 0.73 | 1.51% | 0.34% | 2.7% |
| 20 | 0.50 | 0.70 | 1.46% | 0.32% | 2.5% |
| 40 | 0.53 | 0.72 | 1.54% | 0.31% | 2.5% |
| 60 | 0.51 | 0.70 | 1.49% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.19 | 0.14 | 0.14 | 0.14 | 0.16 | 0.12 | 0.11 | 0.05 | 0.03 | 0.03 | 0.04 | 0.07 | 0.07 | 0.08 | 0.03 | -0.00 | -0.02 | -0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.36 | 0.87 | 0.57 | 0.87 | 0.57 | 0.87 | 0.57 |
| 2023 | 0.13 | 1.01 | 0.64 | 1.01 | 0.64 | 1.01 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 10% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.61% against 2.60%).
- Against the market: long side 0.97% a year (Sharpe 0.58), short side 1.62% (Sharpe 0.70; positive = its names lagged the market); long share 37%. Raw: long 1.90%, short 0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.43% | -0.42 | 0.32 |
| mid | 34% | 0.87% | 0.51 | 0.34 |
| high | 83% | 2.16% | 1.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.160% | -6.1% | 500 |
| TGTX@2013-05-30 | TGTX | 0.133% | 5.1% | 416 |
| TPTX@2019-04-17 |  | 0.115% | 4.4% | 158 |
| MRTX@2013-07-15 | MRTX | 0.114% | 4.4% | 501 |
| KRTX@2019-06-28 | KRTX | -0.108% | -4.1% | 463 |
| DISH@2004-01-02 | DISH | -0.106% | -4.1% | 461 |
| GMHI@2019-03-25 | LAZR | 0.097% | 3.8% | 400 |
| EVA@2015-04-29 | EVA | 0.094% | 3.6% | 378 |
| CYTK@2004-04-29 | CYTK | -0.094% | -3.6% | 500 |
| ACMR@2017-11-03 | ACMR | 0.092% | 3.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00067 | 259.7% | 0.1731% | 3.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00154 | 109.2% | -0.1682% | -3.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00103 | 118.4% | 0.1224% | 2.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00117 | 93.9% | 0.1103% | 2.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00109 | 99.7% | -0.1091% | -2.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00131 | 82.5% | -0.1078% | -2.1% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00133 | 71.8% | -0.0957% | -1.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00131 | 69.7% | -0.0916% | -1.8% |  |
| 2022-11-10 | TGTX@2013-05-30 | TGTX | 0.00133 | 63.4% | 0.0841% | 1.6% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00184 | -44.2% | 0.0814% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.73 | 0.88 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **4,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
