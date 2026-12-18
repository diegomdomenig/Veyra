# r2_fl73_surprisal_warning_score__brd3p

FL73 breadth bucket: -1 for a firm with 3 or more distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 161% / 47% / 132% |
| rank IC (1 session ahead), mean | -0.0132 |
| IC information ratio, annualised | -1.38 |
| IC t-stat (Newey-West, 10 lags) | -2.18 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0123 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 2.82% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.04% / 5.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 1.12 |
| residual Sharpe after momentum and reversal | 0.94 | 1.41 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 1.21 |
| rank IC x 100 | -1.32 | -0.02 |
| IC t-stat | -2.18 | -0.05 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.63 |
| Sharpe, gross, best-net half-life | 0.93 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.98 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.94** | -0.01 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.93 | 0.94 | -0.01 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.08 | -0.05 | 0.06 | -0.11 | -0.01 | -0.01 | -0.15 | 0.05 | 0.05 | 0.03 | 0.12 | 0.01 | -0.03 | 0.06 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 0.93 | 2.82% | 0.69% | 5.5% |
| 2 | 0.45 | 0.65 | 1.83% | 0.56% | 4.5% |
| 5 | 0.34 | 0.53 | 1.38% | 0.51% | 4.1% |
| 10 | 0.30 | 0.48 | 1.22% | 0.48% | 3.8% |
| 20 | 0.32 | 0.49 | 1.26% | 0.45% | 3.6% |
| 40 | 0.34 | 0.52 | 1.30% | 0.42% | 3.3% |
| 60 | 0.33 | 0.51 | 1.22% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.32 | -1.25 | -1.18 | -1.18 | -1.12 | -1.08 | -1.07 | -1.06 | -1.06 | -1.01 | -0.93 | -0.86 | -0.78 | -0.71 | -0.76 | -0.73 | -0.71 | -0.71 | -0.74 | -0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.00 | 0.99 | 0.73 | 0.99 | 0.73 | 0.99 | 0.73 |
| 2023 | -0.64 | 0.88 | 0.67 | 0.88 | 0.67 | 0.88 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 161% of the gross P&L (47% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 4.04% against 3.76%).
- Against the market: long side -2.04% a year (Sharpe -0.70), short side 5.45% (Sharpe 1.09; positive = its names lagged the market); long share -60%. Raw: long -1.14%, short 4.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 3.02% | 1.14 | 0.35 |
| mid | -37% | -1.38% | -0.50 | 0.35 |
| high | 56% | 2.12% | 0.59 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 1.443% | 38.4% | 461 |
| VRX@2004-01-02 | BHC | 1.140% | 30.3% | 478 |
| ARRY@2020-10-15 | ARRY | -1.071% | -28.5% | 501 |
| MARA@2014-07-28 | MARA | -0.923% | -24.6% | 481 |
| SPWRA@2008-09-30 | SPWR | 0.922% | 24.5% | 461 |
| SI@2019-11-07 | SI | 0.885% | 23.5% | 314 |
| GPAC@2015-10-29 | PRPL | 0.795% | 21.1% | 83 |
| CCC@2018-11-02 | CLVT | 0.619% | 16.5% | 501 |
| PRSC@2004-01-02 | MODV | 0.593% | 15.8% | 501 |
| FMCI@2018-09-12 | TTCF | 0.565% | 15.0% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.02002 | 60.9% | -1.2194% | -16.3% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.01719 | 52.2% | -0.8974% | -12.0% |  |
| 2022-07-28 | VRX@2004-01-02 | BHC | -0.02068 | -41.2% | 0.8528% | 11.4% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.01925 | -42.2% | 0.8116% | 10.9% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01554 | 50.3% | -0.7818% | -10.5% |  |
| 2022-07-19 | MARA@2014-07-28 | MARA | -0.01842 | 32.2% | -0.5927% | -7.9% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.02379 | 23.9% | -0.5686% | -7.6% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | -0.01756 | 32.1% | -0.5632% | -7.5% |  |
| 2023-04-12 | CUTR@2004-03-31 | CUTR | -0.01875 | -28.2% | 0.5285% | 7.1% |  |
| 2022-01-10 | IRTC@2016-10-20 | IRTC | -0.01873 | 27.6% | -0.5160% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.52 | -1.32 | -0.77 |

## Trials

Trials in this window, every evaluation counted: **4,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
