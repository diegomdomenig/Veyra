# r2_fq49_owner_earnings_yield__xval_nosbc

Rank of the yield without the stock-pay charge (__nosbc) less its fit on the ranks of EBIT / EV, E/P and book-to-price within industry.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 10% / -15% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 2.20 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.78 |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.90% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 1.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.90 |
| residual Sharpe after momentum and reversal | 1.09 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.96 |
| rank IC x 100 | 0.71 | 1.14 |
| IC t-stat | 2.73 | 3.07 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.32 |
| Sharpe, gross, best-net half-life | 1.11 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.72 |
| best-net half-life | 0 | 0 |
| style R² | 0.57 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.09** | 0.12 | -0.01 | 0.06 |
| unsmoothed (h0) | 1.11 | 1.09 | 0.12 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.31 | -0.36 | -0.03 | -0.09 | -0.18 | 0.23 | 0.03 | -0.17 | 0.23 | 0.23 | 0.32 | 0.69 | 0.35 | -0.12 | 0.57 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.78 | 1.11 | 1.90% | 0.53% | 4.2% |
| 2 | 0.75 | 1.01 | 1.82% | 0.39% | 3.1% |
| 5 | 0.73 | 0.97 | 1.78% | 0.35% | 2.8% |
| 10 | 0.69 | 0.93 | 1.69% | 0.34% | 2.7% |
| 20 | 0.67 | 0.90 | 1.67% | 0.32% | 2.6% |
| 40 | 0.68 | 0.90 | 1.74% | 0.32% | 2.5% |
| 60 | 0.66 | 0.87 | 1.72% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.65 | 0.62 | 0.61 | 0.60 | 0.59 | 0.59 | 0.57 | 0.53 | 0.52 | 0.52 | 0.50 | 0.52 | 0.51 | 0.50 | 0.47 | 0.44 | 0.41 | 0.46 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.99 | 1.61 | 1.32 | 1.61 | 1.32 | 1.61 | 1.32 |
| 2023 | 0.43 | 0.43 | 0.06 | 0.43 | 0.06 | 0.43 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: -8% of the gross P&L (10% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.78% against 2.67%).
- Against the market: long side 1.39% a year (Sharpe 0.95), short side 1.29% (Sharpe 0.74; positive = its names lagged the market); long share 52%. Raw: long 2.31%, short 0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.42% | 1.14 | 0.37 |
| mid | 4% | 0.12% | 0.11 | 0.32 |
| high | 43% | 1.14% | 1.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.125% | -4.7% | 478 |
| SFIX@2017-11-17 | SFIX | -0.123% | -4.6% | 188 |
| EVA@2015-04-29 | EVA | 0.108% | 4.0% | 378 |
| TRHC@2016-09-29 | TRHC | -0.097% | -3.6% | 83 |
| NINE@2018-01-19 | NINE | 0.096% | 3.6% | 81 |
| AVYA@2018-01-17 | AVYA | 0.095% | 3.6% | 104 |
| SHC@2020-11-20 | SHC | -0.093% | -3.5% | 312 |
| ALEC@2019-02-07 | ALEC | -0.093% | -3.5% | 501 |
| SNTA@2007-02-06 | MDGL | -0.092% | -3.4% | 501 |
| UPLD@2014-11-06 | UPLD | -0.090% | -3.3% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00069 | 268.1% | -0.1855% | -3.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00058 | 259.7% | -0.1497% | -2.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00113 | 124.8% | 0.1406% | 2.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00183 | 67.7% | 0.1242% | 2.3% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00117 | 99.7% | -0.1167% | -2.2% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00166 | 65.6% | 0.1091% | 2.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00187 | 52.6% | 0.0982% | 1.8% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00104 | 92.9% | -0.0963% | -1.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00055 | 165.7% | -0.0912% | -1.7% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00186 | -44.9% | -0.0834% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.65 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **4,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
