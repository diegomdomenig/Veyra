# r2_ow73_activist_track_record__exp2_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, v, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.17** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.18 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.21 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 50% / -13% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.02 |
| Sharpe, net, traded one session later | 0.98 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 8.31% |
| daily turnover | 8.4% |
| cost-model cost a year | 8.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.67% / 3.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 1.31 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.93 | 1.03 |
| residual Sharpe after momentum and reversal | 1.18 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.33 |
| rank IC x 100 | 0.51 | 0.98 |
| IC t-stat | 0.85 | 1.72 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.71 |
| Sharpe, gross, best-net half-life | 1.17 | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.02 | 1.21 |
| best-net half-life | 2 | 5 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.17 | **1.18** | -0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.93 | 0.94 | -0.07 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.04 | -0.02 | -0.02 | -0.03 | -0.04 | -0.01 | 0.04 | 0.02 | 0.06 | 0.03 | 0.07 | 0.07 | 0.03 | -0.08 | 0.05 | 1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 0.93 | 6.29% | 1.26% | 10.0% |
| 2 | 1.02 | 1.17 | 8.31% | 1.06% | 8.4% |
| 5 | 0.96 | 1.10 | 7.88% | 0.95% | 7.6% |
| 10 | 0.51 | 0.64 | 3.65% | 0.72% | 5.7% |
| 20 | 0.12 | 0.25 | 0.74% | 0.62% | 4.9% |
| 40 | 0.47 | 0.63 | 2.24% | 0.47% | 3.7% |
| 60 | 0.37 | 0.53 | 1.56% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.23 | 0.21 | -0.02 | -0.13 | -0.20 | -0.49 | -0.36 | -0.36 | -0.12 | 0.20 | 0.35 | 0.57 | 0.36 | 0.56 | 0.41 | 0.68 | 0.36 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.36 | 1.67 | 1.51 | 1.27 | 1.08 | 1.67 | 1.51 |
| 2023 | 0.77 | 0.53 | 0.38 | 0.47 | 0.32 | 0.53 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.17

- Top 1% of name-days: 64% of the gross P&L (50% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 9.86% against 9.55%).
- Against the market: long side 5.67% a year (Sharpe 0.67), short side 3.88% (Sharpe 1.15; positive = its names lagged the market); long share 59%. Raw: long 0.08%, short 9.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 7.13% | 1.70 | 0.21 |
| mid | 18% | 1.70% | 0.20 | 0.32 |
| high | 7% | 0.71% | 0.19 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NEWR@2014-12-12 |  | 3.224% | 33.8% | 357 |
| BLMN@2012-08-08 | BLMN | -2.748% | -28.8% | 370 |
| NYT@2004-01-02 | NYT | -2.697% | -28.2% | 370 |
| FRPT@2014-11-07 | FRPT | 1.830% | 19.2% | 370 |
| ENV@2010-07-29 | ENV | -1.777% | -18.6% | 370 |
| CNXC@2020-12-01 | CNXC | 1.626% | 17.0% | 370 |
| WIX@2013-11-06 | WIX | -1.427% | -14.9% | 370 |
| SWX@2004-01-02 | SWX | -1.389% | -14.5% | 370 |
| PRAA@2004-01-02 | PRAA | 1.059% | 11.1% | 370 |
| NVRO@2014-11-06 | NVRO | 1.018% | 10.7% | 370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-20 | NEWR@2014-12-12 | NEWR | 0.33962 | 17.5% | 5.9532% | 31.4% |  |
| 2022-03-16 | LPSN@2004-01-02 | LPSN | 0.19030 | 15.8% | 3.0047% | 15.8% |  |
| 2023-11-14 | CCC@2018-11-02 | CLVT | 0.23491 | 11.6% | 2.7147% | 14.3% |  |
| 2023-09-05 | BLMN@2012-08-08 | BLMN | 0.38209 | -5.5% | -2.0987% | -11.1% |  |
| 2023-01-04 | BBWI@2021-08-03 | BBWI | 0.17992 | 10.5% | 1.8913% | 10.0% |  |
| 2022-05-06 | ENV@2010-07-29 | ENV | 0.19858 | -9.5% | -1.8824% | -9.9% |  |
| 2022-09-22 | WIX@2013-11-06 | WIX | 0.27835 | -6.4% | -1.7704% | -9.3% |  |
| 2023-12-14 | NVRO@2014-11-06 | NVRO | 0.21888 | 8.0% | 1.7498% | 9.2% |  |
| 2023-11-14 | CNXC@2020-12-01 | CNXC | 0.23469 | 7.2% | 1.6814% | 8.9% |  |
| 2022-07-07 | NEWR@2014-12-12 | NEWR | 0.19292 | 8.7% | 1.6692% | 8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 43% of the gross P&L (50% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 7.92% against 7.72%).
- Against the market: long side 4.59% a year (Sharpe 0.54), short side 3.13% (Sharpe 0.92; positive = its names lagged the market); long share 60%. Raw: long 1.54%, short 6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 4.28% | 1.04 | 0.19 |
| mid | 53% | 4.09% | 0.47 | 0.29 |
| high | -8% | -0.65% | -0.18 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NEWR@2014-12-12 |  | 3.496% | 45.3% | 317 |
| ENV@2010-07-29 | ENV | -1.935% | -25.1% | 330 |
| WIX@2013-11-06 | WIX | -1.799% | -23.3% | 330 |
| NYT@2004-01-02 | NYT | -1.672% | -21.7% | 330 |
| SWX@2004-01-02 | SWX | -1.518% | -19.7% | 330 |
| BLMN@2012-08-08 | BLMN | -1.384% | -17.9% | 330 |
| PRAA@2004-01-02 | PRAA | 1.238% | 16.0% | 330 |
| CCK@2004-01-02 | CCK | 1.218% | 15.8% | 330 |
| CNXC@2020-12-01 | CNXC | 1.181% | 15.3% | 330 |
| FRPT@2014-11-07 | FRPT | 1.140% | 14.8% | 330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-20 | NEWR@2014-12-12 | NEWR | 0.34870 | 17.5% | 6.1125% | 39.8% |  |
| 2022-03-16 | LPSN@2004-01-02 | LPSN | 0.18177 | 15.8% | 2.8701% | 18.7% |  |
| 2023-11-14 | CCC@2018-11-02 | CLVT | 0.23540 | 11.6% | 2.7203% | 17.7% |  |
| 2023-09-05 | BLMN@2012-08-08 | BLMN | 0.38209 | -5.5% | -2.0986% | -13.7% |  |
| 2023-01-04 | BBWI@2021-08-03 | BBWI | 0.18008 | 10.5% | 1.8929% | 12.3% |  |
| 2022-05-06 | ENV@2010-07-29 | ENV | 0.19867 | -9.5% | -1.8833% | -12.3% |  |
| 2022-09-22 | WIX@2013-11-06 | WIX | 0.27839 | -6.4% | -1.7707% | -11.5% |  |
| 2022-07-07 | NEWR@2014-12-12 | NEWR | 0.19577 | 8.7% | 1.6939% | 11.0% |  |
| 2023-11-14 | CNXC@2020-12-01 | CNXC | 0.23515 | 7.2% | 1.6847% | 11.0% |  |
| 2022-11-02 | GSAH@2018-07-30 | VRT | 0.32718 | -5.1% | -1.6756% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.03 | 0.53 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **4,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
