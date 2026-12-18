# r2_ow23_forced_vs_chosen_selling__h21

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); all ACT filers, live 21 sessions (control).

Family OW, catalogue idea OW23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 164% / 20% / 39% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.79% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 0.63 |
| residual Sharpe after momentum and reversal | 1.20 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.62 |
| rank IC x 100 | 0.03 | -0.06 |
| IC t-stat | 0.14 | -0.27 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.02 |
| Sharpe, gross, best-net half-life | 0.98 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.30 |
| best-net half-life | 5 | 60 |
| style R² | 0.09 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.20** | 0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 1.21 | 1.20 | 0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.00 | -0.02 | -0.00 | -0.04 | -0.05 | 0.14 | -0.05 | -0.06 | 0.05 | -0.11 | 0.01 | 0.12 | 0.13 | 0.07 | 0.09 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 1.21 | -1.63% | 3.63% | 28.8% |
| 2 | -0.20 | 1.08 | -0.36% | 2.08% | 16.5% |
| 5 | 0.02 | 0.98 | 0.03% | 1.44% | 11.4% |
| 10 | -0.05 | 0.73 | -0.08% | 1.04% | 8.2% |
| 20 | -0.35 | 0.29 | -0.55% | 0.75% | 6.0% |
| 40 | -0.65 | -0.12 | -1.02% | 0.58% | 4.6% |
| 60 | -0.65 | -0.18 | -1.05% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.08 | 0.02 | 0.08 | 0.28 | 0.14 | 0.05 | 0.06 | 0.26 | 0.07 | -0.07 | 0.13 | 0.25 | 0.22 | 0.17 | 0.25 | 0.16 | 0.18 | 0.14 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.18 | 1.70 | -0.16 | 1.70 | -0.16 | 1.72 | 0.83 |
| 2023 | -0.12 | 0.67 | -1.69 | 0.67 | -1.69 | 0.14 | -0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 164% of the gross P&L (20% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.14% against 2.25%).
- Against the market: long side 1.08% a year (Sharpe 0.63), short side 1.09% (Sharpe 0.59; positive = its names lagged the market); long share 50%. Raw: long 1.99%, short 0.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 2.06% | 1.64 | 0.29 |
| mid | -27% | -0.61% | -0.48 | 0.34 |
| high | 36% | 0.81% | 0.58 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.359% | 16.0% | 333 |
| PTON@2019-09-26 | PTON | -0.199% | -8.9% | 480 |
| QURE@2014-02-05 | QURE | 0.199% | 8.8% | 501 |
| XMTR@2021-06-30 | XMTR | 0.193% | 8.6% | 376 |
| EVA@2015-04-29 | EVA | 0.178% | 7.9% | 378 |
| MARA@2014-07-28 | MARA | -0.170% | -7.6% | 481 |
| SIVB@2004-01-02 |  | 0.170% | 7.5% | 314 |
| CDLX@2018-02-09 | CDLX | 0.161% | 7.2% | 293 |
| SI@2019-11-07 | SI | -0.159% | -7.1% | 314 |
| ITEK@2015-02-18 | RCKT | 0.153% | 6.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00166 | 165.7% | -0.2752% | -6.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00358 | -67.2% | 0.2402% | 5.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00285 | 81.7% | -0.2332% | -5.2% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00463 | -49.4% | 0.2285% | 5.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00081 | 259.7% | 0.2100% | 4.7% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00276 | -74.6% | -0.2059% | -4.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00102 | 198.9% | 0.2022% | 4.5% |  |
| 2023-09-26 | UNFI@2004-01-02 | UNFI | -0.00714 | -27.4% | 0.1959% | 4.4% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00164 | 118.4% | -0.1941% | -4.3% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00257 | 71.8% | -0.1844% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.19 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **1,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
