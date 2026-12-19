# r2_pa60_ll_dimson_multilag__ctrl_l1_1530_ind

Control: the 15:30 lag-1 term of the industry aggregate alone (b_1 from the lags 1-4 fit x the sic2 leave-one-out return net of market from the close of t-1 to 15:30 of t).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / 34% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.19 |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -4.15 |
| annual return, net of 5 bps | -2.19% |
| daily turnover | 17.3% |
| cost-model cost a year | 7.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.13 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.03 |
| residual Sharpe after momentum and reversal | 0.37 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.08 |
| rank IC x 100 | 0.27 | 0.20 |
| IC t-stat | 2.07 | 1.28 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.05 |
| Sharpe, gross, best-net half-life | 0.14 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.26 | -1.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.37** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.37 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.06 | -0.08 | 0.12 | -0.05 | 0.08 | 0.03 | -0.02 | 0.04 | 0.03 | 0.04 | 0.03 | -0.02 | -0.06 | 0.05 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.19 | 0.35 | -15.59% | 15.87% | 126.0% |
| 2 | -6.62 | -0.14 | -10.94% | 10.45% | 82.9% |
| 5 | -5.05 | -0.73 | -8.49% | 7.02% | 55.7% |
| 10 | -3.79 | -0.67 | -6.44% | 5.06% | 40.1% |
| 20 | -2.62 | -0.42 | -4.59% | 3.61% | 28.7% |
| 40 | -1.72 | -0.08 | -2.98% | 2.59% | 20.6% |
| 60 | -1.26 | 0.14 | -2.19% | 2.18% | 17.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | -0.01 | -0.04 | -0.16 | -0.22 | -0.20 | -0.14 | -0.03 | 0.09 | -0.02 | -0.27 | 0.09 | 0.03 | 0.04 | 0.14 | -0.05 | -0.18 | 0.21 | 0.05 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.25 | -0.30 | -10.35 | -0.30 | -10.35 | 0.27 | -1.18 |
| 2023 | 0.29 | 1.06 | -10.02 | 1.06 | -10.02 | 0.01 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.93% against 0.53%).
- Against the market: long side -0.57% a year (Sharpe -0.45), short side 1.11% (Sharpe 0.81; positive = its names lagged the market); long share -104%. Raw: long 0.36%, short 0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -124% | -0.66% | -0.63 | 0.34 |
| mid | 21% | 0.11% | 0.12 | 0.32 |
| high | 202% | 1.08% | 1.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDLX@2018-02-09 | CDLX | 0.213% | 39.9% | 293 |
| RKT@2020-08-06 | RKT | 0.161% | 30.1% | 475 |
| QTRX@2017-12-07 | QTRX | 0.160% | 30.0% | 501 |
| ROAD@2018-05-04 | ROAD | 0.130% | 24.3% | 501 |
| EBIX@2004-01-02 | EBIX | -0.127% | -23.9% | 482 |
| BBBY@2004-01-02 | BBBY | -0.125% | -23.4% | 190 |
| EVBG@2016-09-16 | EVBG | -0.122% | -22.9% | 501 |
| APPY@2007-08-28 | RIOT | -0.109% | -20.4% | 421 |
| NCNO@2020-07-14 | NCNO | 0.103% | 19.2% | 495 |
| ACCD@2020-07-02 | ACCD | -0.102% | -19.1% | 475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00229 | 69.7% | 0.1596% | 15.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00079 | 198.9% | -0.1562% | -14.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00058 | 259.7% | -0.1501% | -14.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00142 | -80.4% | 0.1143% | 10.8% | yes |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00136 | -80.6% | 0.1095% | 10.3% | yes |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00215 | 50.3% | 0.1079% | 10.2% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00161 | 58.8% | -0.0944% | -8.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00074 | 124.8% | -0.0924% | -8.7% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00099 | 92.9% | -0.0917% | -8.6% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00103 | 87.8% | -0.0902% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.12 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **7,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
