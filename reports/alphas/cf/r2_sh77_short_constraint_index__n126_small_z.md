# r2_sh77_short_constraint_index__n126_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fd_126 in components 1 and 4, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.86** |
| Sharpe, gross, unsmoothed | 1.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.84 / 1.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.02 / 2.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.45 |
| Sharpe, net, traded one session later | 1.55 |
| Sharpe, net of the cost model ($100M) | 1.17 |
| annual return, net of 5 bps | 5.06% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 4.49% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.86 | 1.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.86 | 1.11 |
| residual Sharpe after momentum and reversal | 1.84 | 1.68 |
| Sharpe, gross, returns clipped at ±30% | 2.02 | 1.19 |
| rank IC x 100 | 0.51 | 1.01 |
| IC t-stat | 2.68 | 3.57 |
| P&L t-stat, gross, unsmoothed | 2.74 | 1.83 |
| Sharpe, gross, best-net half-life | 1.76 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.55 | 0.95 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.91 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.86 | **1.84** | 0.09 | 0.03 | 0.02 |
| unsmoothed (h0) | 1.86 | 1.84 | 0.09 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.33 | -0.34 | -0.14 | -0.03 | -0.61 | 0.21 | -0.05 | -0.03 | 0.37 | 0.08 | 0.37 | 0.47 | 0.36 | -0.17 | 0.60 | 1.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.45 | 1.86 | 4.53% | 1.01% | 8.0% |
| 2 | 1.41 | 1.72 | 4.44% | 0.70% | 5.5% |
| 5 | 1.41 | 1.68 | 4.47% | 0.58% | 4.6% |
| 10 | 1.43 | 1.66 | 4.53% | 0.51% | 4.0% |
| 20 | 1.44 | 1.66 | 4.61% | 0.45% | 3.6% |
| 40 | 1.50 | 1.71 | 4.86% | 0.42% | 3.3% |
| 60 | 1.55 | 1.76 | 5.06% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.53 | 0.46 | 0.40 | 0.37 | 0.42 | 0.44 | 0.43 | 0.43 | 0.44 | 0.45 | 0.53 | 0.52 | 0.51 | 0.46 | 0.49 | 0.52 | 0.52 | 0.49 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.48 | 1.71 | 1.31 | 1.71 | 1.31 | 1.74 | 1.55 |
| 2023 | 0.55 | 2.03 | 1.61 | 2.03 | 1.61 | 1.80 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.86

- Top 1% of name-days: -6% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 2.02 (return a year 6.11% against 5.79%).
- Against the market: long side 0.94% a year (Sharpe 0.37), short side 4.77% (Sharpe 1.47; positive = its names lagged the market); long share 16%. Raw: long 1.86%, short 3.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 4.39% | 1.15 | 0.67 |
| mid | 24% | 1.41% | 0.40 | 0.33 |
| high | -0% | -0.01% | -0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.327% | 5.6% | 377 |
| RETA@2016-05-26 | RETA | -0.288% | -5.0% | 296 |
| RYTM@2017-10-05 | RYTM | -0.277% | -4.8% | 431 |
| BLNK@2018-02-14 | BLNK | 0.266% | 4.6% | 377 |
| PRVB@2018-07-24 | PRVB | -0.212% | -3.7% | 70 |
| RKT@2020-08-06 | RKT | -0.200% | -3.5% | 387 |
| GRPN@2011-11-04 | GRPN | 0.182% | 3.1% | 375 |
| LPSN@2004-01-02 | LPSN | 0.182% | 3.1% | 314 |
| ACCD@2020-07-02 | ACCD | 0.181% | 3.1% | 501 |
| QTRX@2017-12-07 | QTRX | 0.180% | 3.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00278 | 198.9% | -0.5532% | -4.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00185 | 259.7% | -0.4812% | -4.2% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00372 | 66.5% | -0.2470% | -2.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00178 | 118.4% | 0.2109% | 1.8% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00383 | 54.1% | -0.2073% | -1.8% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00077 | 268.1% | -0.2055% | -1.8% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00384 | 50.3% | -0.1934% | -1.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00238 | -80.6% | 0.1915% | 1.7% | yes |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00270 | 69.3% | -0.1874% | -1.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00102 | 165.7% | -0.1691% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.56 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **5,706**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
