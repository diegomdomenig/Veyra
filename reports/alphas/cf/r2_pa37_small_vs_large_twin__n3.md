# r2_pa37_small_vs_large_twin__n3

PA37 with the residual summed over 3 sessions.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 10% / 76% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.95 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 12.3% |
| cost-model cost a year | 6.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / -0.29% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 1.04 |
| residual Sharpe after momentum and reversal | 0.71 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.86 |
| rank IC x 100 | -0.20 | -0.08 |
| IC t-stat | -0.75 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.82 | 1.41 |
| Sharpe, gross, best-net half-life | 0.32 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.71** | 0.03 | 0.55 | 0.60 |
| unsmoothed (h0) | 0.60 | 0.71 | 0.03 | 0.55 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.45 | 0.36 | -0.04 | -0.01 | -0.01 | 0.35 | -0.56 | -0.30 | -0.01 | -0.40 | 0.09 | 0.11 | -0.11 | 0.03 | 0.00 | 0.53 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.95 | 0.60 | -8.46% | 9.94% | 78.9% |
| 2 | -1.33 | 0.44 | -4.49% | 5.74% | 45.6% |
| 5 | -0.96 | 0.22 | -3.47% | 4.02% | 31.9% |
| 10 | -0.69 | 0.19 | -2.54% | 3.00% | 23.8% |
| 20 | -0.46 | 0.21 | -1.74% | 2.28% | 18.1% |
| 40 | -0.31 | 0.21 | -1.21% | 1.77% | 14.0% |
| 60 | -0.14 | 0.32 | -0.56% | 1.54% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.56 | -0.33 | 0.03 | -0.05 | 0.04 | -0.40 | -0.25 | -0.22 | -0.11 | -0.06 | 0.01 | 0.02 | 0.11 | 0.03 | -0.10 | -0.45 | -0.21 | 0.35 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.44 | -0.12 | -3.20 | -0.12 | -3.20 | 0.19 | -0.25 |
| 2023 | 0.04 | 1.68 | -2.70 | 1.68 | -2.70 | 0.47 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 124% of the gross P&L (10% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.95% against 1.73%).
- Against the market: long side 0.86% a year (Sharpe 0.40), short side 0.87% (Sharpe 0.42; positive = its names lagged the market); long share 50%. Raw: long 1.80%, short -0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.48% | 0.23 | 0.66 |
| mid | 72% | 1.25% | 0.85 | 0.34 |
| high | 0% | 0.00% | 0.14 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.262% | 15.2% | 269 |
| RXDX@2021-03-12 | RXDX | 0.174% | 10.1% | 44 |
| TPIC@2016-07-22 | TPIC | 0.174% | 10.1% | 432 |
| PRVB@2018-07-24 | PRVB | 0.171% | 9.9% | 45 |
| BTAI@2018-03-08 | BTAI | -0.152% | -8.8% | 413 |
| AUPH@2014-09-02 | AUPH | 0.151% | 8.7% | 348 |
| BBIO@2019-06-27 | BBIO | 0.150% | 8.7% | 277 |
| ITEK@2015-02-18 | RCKT | 0.134% | 7.8% | 485 |
| PRO@2007-06-28 | PRO | 0.126% | 7.3% | 501 |
| QTRX@2017-12-07 | QTRX | 0.125% | 7.2% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00223 | 198.9% | 0.4437% | 12.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00229 | 165.7% | 0.3796% | 11.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00132 | 259.7% | 0.3431% | 10.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00181 | 118.4% | -0.2147% | -6.2% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00260 | 67.7% | 0.1763% | 5.1% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00200 | 68.5% | 0.1369% | 4.0% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00202 | -56.9% | 0.1148% | 3.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00119 | 93.9% | -0.1116% | -3.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00163 | -67.2% | -0.1098% | -3.2% |  |
| 2022-12-02 | AVXL@2015-10-28 | AVXL | 0.00292 | 35.9% | 0.1047% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | 0.25 | nan |

## Trials

Trials in this window, every evaluation counted: **6,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
