# r2_pa57_ll_big_small_ind__g1_1530_mkt

PA57 at 15:30 with gamma = 1: the leaders' residual of t-1 plus close of t-1 to 15:30 of t / the follower's sd, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 9% / 11% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 12.0% |
| cost-model cost a year | 4.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 1.48% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 61% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.86.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.46 |
| residual Sharpe after momentum and reversal | 0.97 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.54 |
| rank IC x 100 | 0.34 | 0.23 |
| IC t-stat | 0.81 | 0.45 |
| P&L t-stat, gross, unsmoothed | 1.25 | 0.67 |
| Sharpe, gross, best-net half-life | 0.45 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.97** | -0.06 | -0.24 | 0.11 |
| unsmoothed (h0) | 0.90 | 0.97 | -0.06 | -0.24 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.18 | 0.03 | 0.03 | -0.00 | -0.20 | 0.38 | 0.26 | -0.01 | 0.18 | 0.07 | 0.12 | 0.10 | 0.09 | 0.02 | 0.24 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.90 | -8.13% | 11.51% | 91.3% |
| 2 | -1.08 | 0.73 | -4.51% | 7.31% | 58.0% |
| 5 | -0.53 | 0.74 | -2.20% | 5.01% | 39.8% |
| 10 | -0.32 | 0.62 | -1.33% | 3.65% | 29.0% |
| 20 | -0.29 | 0.41 | -1.19% | 2.62% | 20.8% |
| 40 | -0.11 | 0.41 | -0.44% | 1.83% | 14.6% |
| 60 | 0.01 | 0.45 | 0.03% | 1.52% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.37 | 0.26 | -0.03 | 0.14 | 0.38 | 0.10 | -0.04 | 0.69 | 0.34 | 0.03 | -0.07 | 0.30 | -0.01 | -1.02 | -1.01 | -0.03 | 0.23 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.43 | 1.15 | -1.63 | 1.15 | -1.63 | 0.14 | -0.25 |
| 2023 | 0.26 | 0.63 | -2.46 | 0.63 | -2.46 | 0.85 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 8% of the gross P&L (9% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 4.04% against 3.63%).
- Against the market: long side 2.72% a year (Sharpe 1.05), short side 0.92% (Sharpe 0.35; positive = its names lagged the market); long share 75%. Raw: long 3.65%, short -0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.16% | 0.52 | 0.48 |
| mid | 58% | 2.10% | 1.11 | 0.43 |
| high | 10% | 0.37% | 0.56 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRS@2004-01-02 | CRS | 0.102% | 2.8% | 501 |
| SITM@2019-11-21 | SITM | 0.101% | 2.8% | 464 |
| CRMT@2004-01-02 | CRMT | -0.100% | -2.7% | 501 |
| EVA@2015-04-29 | EVA | -0.099% | -2.7% | 207 |
| RLGY@2012-10-11 | HOUS | 0.097% | 2.7% | 461 |
| PLL@2020-09-28 | PLL | 0.097% | 2.7% | 474 |
| WOW@2017-05-25 | WOW | 0.096% | 2.6% | 356 |
| PAMT@2012-03-22 | HEAR | 0.094% | 2.6% | 291 |
| URBN@2004-01-02 | URBN | -0.094% | -2.6% | 501 |
| LPRO@2020-06-11 | LPRO | 0.092% | 2.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00109 | 124.8% | -0.1364% | -1.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00142 | 93.9% | -0.1330% | -1.8% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00181 | -67.2% | -0.1218% | -1.7% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00142 | 81.8% | -0.1159% | -1.6% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00241 | 39.1% | -0.0941% | -1.3% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00078 | 118.4% | -0.0918% | -1.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00031 | 268.1% | -0.0827% | -1.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00152 | 52.6% | 0.0802% | 1.1% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | 0.00168 | -44.4% | -0.0747% | -1.0% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00124 | -56.9% | 0.0706% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.52 | 1.30 |

## Trials

Trials in this window, every evaluation counted: **6,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
