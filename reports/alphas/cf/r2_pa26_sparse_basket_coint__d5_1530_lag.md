# r2_pa26_sparse_basket_coint__d5_1530_lag

__d5_1530 with the coefficients of the previous rebuild (every spread value at least 21 sessions out of sample).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 10% / 0% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.66 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.88% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.98 |
| residual Sharpe after momentum and reversal | 1.12 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.97 |
| rank IC x 100 | 0.09 | 0.09 |
| IC t-stat | 0.39 | 0.38 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.40 |
| Sharpe, gross, best-net half-life | 0.41 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **1.12** | -0.05 | 0.36 | 0.49 |
| unsmoothed (h0) | 0.89 | 1.12 | -0.05 | 0.36 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.46 | 0.35 | -0.12 | -0.06 | -0.05 | 0.31 | -0.67 | -0.30 | -0.05 | -0.36 | 0.23 | 0.26 | 0.06 | 0.21 | -0.08 | 0.71 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.66 | 0.89 | -5.87% | 7.59% | 60.2% |
| 2 | -1.21 | 0.70 | -2.87% | 4.29% | 34.1% |
| 5 | -0.94 | 0.43 | -2.34% | 3.16% | 25.1% |
| 10 | -0.68 | 0.38 | -1.73% | 2.45% | 19.4% |
| 20 | -0.33 | 0.41 | -0.90% | 1.77% | 14.0% |
| 40 | -0.11 | 0.40 | -0.34% | 1.29% | 10.2% |
| 60 | -0.03 | 0.41 | -0.09% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.28 | -0.15 | -0.26 | -0.16 | -0.18 | -0.15 | -0.17 | -0.24 | -0.28 | -0.20 | -0.14 | -0.11 | -0.06 | -0.18 | -0.20 | -0.16 | -0.15 | -0.18 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.04 | 0.81 | -2.34 | 0.81 | -2.34 | -0.12 | -0.53 |
| 2023 | 0.13 | 1.02 | -3.14 | 1.02 | -3.14 | 1.01 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 38% of the gross P&L (10% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.90% against 1.97%).
- Against the market: long side 1.10% a year (Sharpe 0.83), short side 0.87% (Sharpe 0.68; positive = its names lagged the market); long share 56%. Raw: long 2.03%, short -0.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.37% | -0.37 | 0.31 |
| mid | 64% | 1.27% | 1.15 | 0.33 |
| high | 54% | 1.07% | 1.00 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRTX@2019-06-28 | KRTX | 0.100% | 5.1% | 380 |
| MRTX@2013-07-15 | MRTX | -0.090% | -4.6% | 374 |
| AFRM@2021-01-13 | AFRM | -0.089% | -4.5% | 355 |
| LAC@2018-01-25 | LAAC | -0.089% | -4.5% | 379 |
| CRSP@2016-10-19 | CRSP | 0.088% | 4.4% | 381 |
| AXNX@2018-10-31 | AXNX | 0.082% | 4.2% | 501 |
| ASO@2020-10-02 | ASO | 0.078% | 3.9% | 480 |
| SMTC@2004-01-02 | SMTC | -0.077% | -3.9% | 357 |
| EXPE@2005-08-09 | EXPE | -0.075% | -3.8% | 480 |
| ABMD@2004-01-02 | ABMD | 0.074% | 3.8% | 223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00166 | 81.7% | 0.1358% | 3.5% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00132 | 82.5% | -0.1093% | -2.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00116 | 87.5% | -0.1012% | -2.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00081 | 124.8% | 0.1010% | 2.6% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00136 | 71.8% | 0.0978% | 2.5% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00165 | -55.0% | -0.0908% | -2.3% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00144 | -61.5% | 0.0885% | 2.3% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00088 | 99.7% | 0.0876% | 2.2% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00166 | -50.6% | -0.0841% | -2.1% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00167 | -47.1% | -0.0787% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.24 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **4,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
