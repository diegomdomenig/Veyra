# r2_sh77_short_constraint_index__fails_n126_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), fd_126 in component 1, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.69** |
| Sharpe, gross, unsmoothed | 1.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.91 / 1.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.42 |
| Sharpe, net, traded one session later | 1.49 |
| Sharpe, net of the cost model ($100M) | 1.06 |
| annual return, net of 5 bps | 5.19% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 5.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.69 | 1.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.69 | 1.13 |
| residual Sharpe after momentum and reversal | 1.68 | 1.64 |
| Sharpe, gross, returns clipped at ±30% | 1.91 | 1.24 |
| rank IC x 100 | 0.28 | 0.74 |
| IC t-stat | 1.33 | 2.74 |
| P&L t-stat, gross, unsmoothed | 2.57 | 1.83 |
| Sharpe, gross, best-net half-life | 1.66 | 1.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.47 | 1.01 |
| best-net half-life | 60 | 0 |
| style R² | 0.52 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.69 | **1.68** | 0.06 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.69 | 1.68 | 0.06 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.31 | -0.37 | -0.17 | 0.03 | -0.53 | 0.13 | -0.03 | -0.06 | 0.36 | 0.05 | 0.33 | 0.45 | 0.33 | -0.20 | 0.52 | 1.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.42 | 1.69 | 4.92% | 0.70% | 5.5% |
| 2 | 1.39 | 1.63 | 4.82% | 0.56% | 4.4% |
| 5 | 1.40 | 1.62 | 4.86% | 0.51% | 4.0% |
| 10 | 1.41 | 1.62 | 4.91% | 0.47% | 3.7% |
| 20 | 1.41 | 1.61 | 4.91% | 0.45% | 3.5% |
| 40 | 1.42 | 1.62 | 5.01% | 0.43% | 3.4% |
| 60 | 1.47 | 1.66 | 5.19% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.27 | 0.24 | 0.26 | 0.28 | 0.28 | 0.30 | 0.25 | 0.23 | 0.27 | 0.29 | 0.31 | 0.32 | 0.29 | 0.29 | 0.31 | 0.30 | 0.28 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | 1.92 | 1.65 | 1.92 | 1.65 | 1.79 | 1.61 |
| 2023 | 0.28 | 1.44 | 1.15 | 1.44 | 1.15 | 1.53 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.69

- Top 1% of name-days: -12% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.91 (return a year 6.28% against 5.87%).
- Against the market: long side 0.52% a year (Sharpe 0.17), short side 5.24% (Sharpe 1.26; positive = its names lagged the market); long share 9%. Raw: long 1.43%, short 4.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 4.13% | 1.16 | 0.65 |
| mid | 30% | 1.75% | 0.53 | 0.35 |
| high | -0% | -0.02% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -0.405% | -6.9% | 70 |
| EVA@2015-04-29 | EVA | 0.403% | 6.9% | 377 |
| RYTM@2017-10-05 | RYTM | -0.325% | -5.5% | 431 |
| BLNK@2018-02-14 | BLNK | 0.295% | 5.0% | 377 |
| AEHR@2004-01-02 | AEHR | -0.292% | -5.0% | 307 |
| CUTR@2004-03-31 | CUTR | 0.279% | 4.8% | 461 |
| MOTV@2021-02-01 | FRGE | 0.252% | 4.3% | 63 |
| LPG@2014-05-08 | LPG | -0.239% | -4.1% | 501 |
| GRPN@2011-11-04 | GRPN | 0.229% | 3.9% | 375 |
| VACQ@2020-11-24 | RKLB | 0.226% | 3.8% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00352 | 259.7% | -0.9136% | -7.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00466 | 66.5% | -0.3100% | -2.7% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00550 | 50.3% | -0.2768% | -2.4% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00486 | 54.1% | -0.2633% | -2.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00191 | 135.8% | -0.2593% | -2.2% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00155 | 165.7% | -0.2572% | -2.2% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00214 | 118.4% | 0.2537% | 2.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00327 | -67.2% | 0.2193% | 1.9% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00305 | 69.3% | -0.2116% | -1.8% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00455 | -45.6% | 0.2077% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.41 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **5,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
