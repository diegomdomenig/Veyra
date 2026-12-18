# r2_fq53_multiple_residual_quality

Minus the residual of ln(EV / TTM revenue) from a monthly cross-sectional Huber fit on gross margin, operating margin, a loss dummy, revenue growth, R&D / revenue, ln assets, debt / assets, gross-margin instability (FQ23) and 2-digit SIC dummies; recomputed daily with the current EV and the latest fit; ex-financials (variant a).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 10% / -3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.75 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 2.57% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.92 |
| residual Sharpe after momentum and reversal | 1.03 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.93 |
| rank IC x 100 | 0.25 | 0.04 |
| IC t-stat | 0.65 | 0.10 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.18 |
| Sharpe, gross, best-net half-life | 0.98 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 | 0.72 |
| best-net half-life | 0 | 0 |
| style R² | 0.73 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **1.03** | -0.12 | 0.06 | 0.04 |
| unsmoothed (h0) | 0.98 | 1.03 | -0.12 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.10 | -0.33 | -0.21 | -0.12 | 0.05 | -0.15 | -0.12 | -0.23 | 0.06 | 0.44 | 0.63 | 0.51 | 0.58 | -0.20 | 0.73 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.75 | 0.98 | 2.57% | 0.52% | 4.1% |
| 2 | 0.71 | 0.89 | 2.43% | 0.37% | 2.9% |
| 5 | 0.69 | 0.86 | 2.35% | 0.34% | 2.7% |
| 10 | 0.67 | 0.84 | 2.29% | 0.32% | 2.6% |
| 20 | 0.65 | 0.82 | 2.23% | 0.31% | 2.5% |
| 40 | 0.67 | 0.83 | 2.29% | 0.31% | 2.4% |
| 60 | 0.68 | 0.85 | 2.32% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.20 | 0.14 | 0.12 | 0.11 | 0.12 | 0.09 | 0.09 | 0.04 | 0.01 | 0.01 | 0.02 | 0.05 | 0.05 | 0.07 | -0.01 | -0.04 | -0.05 | -0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.56 | 1.21 | 1.00 | 1.21 | 1.00 | 1.21 | 1.00 |
| 2023 | -0.06 | 0.69 | 0.44 | 0.69 | 0.44 | 0.69 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: -3% of the gross P&L (10% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.49% against 3.34%).
- Against the market: long side 1.54% a year (Sharpe 0.91), short side 1.79% (Sharpe 0.70; positive = its names lagged the market); long share 46%. Raw: long 2.47%, short 0.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.16% | -0.13 | 0.32 |
| mid | 42% | 1.41% | 0.87 | 0.34 |
| high | 62% | 2.09% | 1.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.163% | -4.9% | 500 |
| IMGN@2004-01-02 | IMGN | -0.133% | -4.0% | 210 |
| DISH@2004-01-02 | DISH | -0.114% | -3.4% | 461 |
| CLII@2020-11-20 | EVGO | 0.113% | 3.4% | 235 |
| PRVB@2018-07-24 |  | 0.109% | 3.3% | 80 |
| TMDX@2019-05-02 | TMDX | -0.102% | -3.1% | 501 |
| BLNK@2018-02-14 | BLNK | 0.101% | 3.0% | 419 |
| GMHI@2019-03-25 | LAZR | 0.099% | 2.9% | 400 |
| SFIX@2017-11-17 | SFIX | -0.093% | -2.8% | 188 |
| OM@2020-09-15 | OM | 0.090% | 2.7% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00097 | 259.7% | 0.2521% | 3.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00121 | 135.8% | -0.1639% | -2.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00149 | 109.2% | -0.1624% | -2.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00069 | 198.9% | -0.1363% | -2.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00112 | 93.9% | 0.1055% | 1.6% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00126 | 82.5% | -0.1044% | -1.6% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00206 | -44.2% | 0.0909% | 1.4% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00118 | 71.8% | -0.0850% | -1.3% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00147 | 54.0% | -0.0796% | -1.2% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00145 | 54.1% | -0.0785% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | 0.67 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **4,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
