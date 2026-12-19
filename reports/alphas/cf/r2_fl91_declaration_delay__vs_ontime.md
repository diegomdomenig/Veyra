# r2_fl91_declaration_delay__vs_ontime

FL91 late against on-time (gated, post hoc): among regular payers in the 63 sessions from E + 7 days (E as in the main), -1 while no new dividend record is known, 0 for those whose record came; names outside the window neutral; members only.

Family FL, catalogue idea FL91; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.47** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.45 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.54 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 30% / 49% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0263 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.25 |
| Sharpe, net, traded one session later | 1.25 |
| Sharpe, net of the cost model ($100M) | 1.09 |
| annual return, net of 5 bps | 4.01% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.51% / 2.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.47 | 1.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 1.13 | 0.79 |
| residual Sharpe after momentum and reversal | 1.45 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.54 | 1.29 |
| rank IC x 100 | 0.37 | 0.35 |
| IC t-stat | 1.20 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.08 |
| Sharpe, gross, best-net half-life | 1.47 | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.25 | 1.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.47 | **1.45** | 0.07 | 0.01 | 0.01 |
| unsmoothed (h0) | 1.13 | 1.11 | 0.10 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.13 | 0.02 | -0.08 | -0.19 | 0.11 | -0.03 | 0.13 | 0.10 | 0.01 | 0.10 | 0.18 | 0.20 | -0.04 | 0.11 | 1.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 1.13 | 3.27% | 3.88% | 30.8% |
| 2 | 0.67 | 1.06 | 3.84% | 2.04% | 16.2% |
| 5 | 0.71 | 1.02 | 3.73% | 1.36% | 10.8% |
| 10 | 0.78 | 1.03 | 3.68% | 0.97% | 7.7% |
| 20 | 1.00 | 1.23 | 4.13% | 0.68% | 5.4% |
| 40 | 1.25 | 1.46 | 4.37% | 0.50% | 3.9% |
| 60 | 1.25 | 1.47 | 4.01% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.31 | 0.36 | 0.42 | 0.46 | 0.37 | 0.43 | 0.33 | 0.38 | 0.60 | 0.45 | 0.34 | 0.10 | -0.02 | 0.07 | 0.12 | 0.10 | 0.02 | -0.01 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.48 | 1.08 | 0.80 | 1.30 | 0.46 | 1.08 | 0.80 |
| 2023 | 0.27 | 1.77 | 1.59 | 1.03 | 0.54 | 1.77 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.47

- Top 1% of name-days: 59% of the gross P&L (30% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 4.80% against 4.68%).
- Against the market: long side 2.51% a year (Sharpe 0.59), short side 2.14% (Sharpe 0.46; positive = its names lagged the market); long share 54%. Raw: long 3.44%, short 1.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 2.13% | 0.82 | 0.28 |
| mid | 27% | 1.26% | 0.84 | 0.30 |
| high | 28% | 1.29% | 0.70 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTL@2004-01-02 | LUMN | 1.234% | 26.4% | 291 |
| BLI@2004-01-02 | BIG | 1.000% | 21.4% | 461 |
| OMI@2004-01-02 | OMI | 0.850% | 18.2% | 459 |
| CWH@2016-10-07 | CWH | -0.791% | -16.9% | 501 |
| INTC@2004-01-02 | INTC | -0.598% | -12.8% | 501 |
| BRKS@2004-01-02 | AZTA | 0.558% | 11.9% | 501 |
| EBIX@2004-01-02 | EBIX | 0.335% | 7.2% | 482 |
| VTRS@2020-11-17 | VTRS | 0.307% | 6.6% | 241 |
| MHP@2004-01-02 | SPGI | -0.294% | -6.3% | 501 |
| COG@2004-01-02 | CTRA | -0.286% | -6.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-08 | CTL@2004-01-02 | LUMN | -0.05491 | -20.8% | 1.1445% | 12.3% |  |
| 2023-08-29 | BLI@2004-01-02 | BIG | -0.03977 | 26.8% | -1.0638% | -11.4% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.01643 | 57.7% | -0.9471% | -10.2% |  |
| 2023-08-10 | EBIX@2004-01-02 | EBIX | -0.02628 | -31.9% | 0.8377% | 9.0% |  |
| 2023-11-09 | PRA@2004-01-02 | PRA | -0.03617 | -21.3% | 0.7697% | 8.3% |  |
| 2022-10-12 | OMI@2004-01-02 | OMI | -0.02005 | -35.0% | 0.7012% | 7.5% |  |
| 2023-11-14 | CWH@2016-10-07 | CWH | -0.05385 | 10.5% | -0.5634% | -6.1% |  |
| 2023-04-11 | EBIX@2004-01-02 | EBIX | -0.02515 | 22.1% | -0.5547% | -6.0% |  |
| 2023-08-30 | BLI@2004-01-02 | BIG | -0.04029 | -12.7% | 0.5112% | 5.5% |  |
| 2023-08-09 | EBIX@2004-01-02 | EBIX | -0.02645 | -17.3% | 0.4575% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 74% of the gross P&L (47% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 6.76% against 7.40%).
- Against the market: long side 5.52% a year (Sharpe 1.12), short side 1.73% (Sharpe 0.24; positive = its names lagged the market); long share 76%. Raw: long 5.39%, short 2.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 1.27% | 0.31 | 0.26 |
| mid | 60% | 4.41% | 1.23 | 0.31 |
| high | 23% | 1.73% | 0.36 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 2.521% | 34.0% | 329 |
| CWH@2016-10-07 | CWH | 1.516% | 20.5% | 185 |
| PRA@2004-01-02 | PRA | -1.340% | -18.1% | 120 |
| BRKS@2004-01-02 | AZTA | 1.292% | 17.4% | 90 |
| CTL@2004-01-02 | LUMN | 0.948% | 12.8% | 285 |
| PKG@2004-01-02 | PKG | 0.943% | 12.7% | 216 |
| BER@2004-01-02 | WRB | -0.918% | -12.4% | 449 |
| HE@2004-01-02 | HE | -0.840% | -11.3% | 491 |
| PFG@2004-01-02 | PFG | -0.785% | -10.6% | 333 |
| NUE@2004-01-02 | NUE | 0.784% | 10.6% | 426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.04449 | -49.4% | 2.1967% | 14.9% |  |
| 2023-08-29 | BLI@2004-01-02 | BIG | -0.06880 | 26.8% | -1.8406% | -12.5% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.04013 | -43.3% | 1.7373% | 11.8% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | -0.06280 | 26.8% | -1.6817% | -11.4% |  |
| 2022-12-15 | NUE@2004-01-02 | NUE | -0.17172 | -9.3% | 1.6054% | 10.9% |  |
| 2022-02-25 | FL@2004-01-02 | FL | -0.04843 | -29.8% | 1.4432% | 9.8% |  |
| 2023-12-13 | ABM@2004-01-02 | ABM | -0.07587 | 17.9% | -1.3580% | -9.2% |  |
| 2022-10-13 | FTS@2016-10-14 | FTS | -0.28362 | 4.5% | -1.2884% | -8.8% |  |
| 2023-04-26 | FRC@2010-12-09 | FRC | -0.04289 | -29.8% | 1.2761% | 8.7% |  |
| 2023-02-08 | CTL@2004-01-02 | LUMN | -0.05749 | -20.8% | 1.1981% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.22 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **5,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
