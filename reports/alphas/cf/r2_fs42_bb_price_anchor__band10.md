# r2_fs42_bb_price_anchor__band10

Leg: 1 where the close of t-1 is within 10% of the anchor either way, 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 495% / 9% / 104% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 58% |
| event IC (scored names only), mean / t-stat | -0.0090 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.74 |
| Sharpe, net, traded one session later | -1.26 |
| Sharpe, net of the cost model ($100M) | -2.59 |
| annual return, net of 5 bps | -2.36% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / -2.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.30.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | -0.20 |
| residual Sharpe after momentum and reversal | 0.06 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.22 |
| rank IC x 100 | -0.25 | -0.28 |
| IC t-stat | -0.90 | -0.89 |
| P&L t-stat, gross, unsmoothed | 0.11 | -0.33 |
| Sharpe, gross, best-net half-life | -0.15 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.12 | -0.55 |
| best-net half-life | 2 | 60 |
| style R² | 0.07 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.06** | 0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.07 | 0.06 | 0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.05 | 0.02 | -0.06 | -0.11 | 0.09 | 0.07 | -0.09 | 0.02 | 0.06 | 0.10 | -0.03 | 0.02 | 0.03 | 0.07 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.07 | -3.76% | 3.65% | 29.0% |
| 2 | -1.12 | -0.15 | -2.36% | 1.79% | 14.2% |
| 5 | -1.20 | -0.50 | -2.53% | 1.23% | 9.8% |
| 10 | -1.57 | -1.02 | -3.32% | 0.92% | 7.3% |
| 20 | -1.83 | -1.33 | -3.72% | 0.77% | 6.1% |
| 40 | -1.32 | -0.89 | -2.66% | 0.61% | 4.8% |
| 60 | -1.19 | -0.78 | -2.38% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.12 | -0.12 | -0.16 | -0.22 | -0.38 | -0.37 | -0.27 | -0.33 | -0.39 | -0.59 | -0.44 | -0.36 | -0.28 | -0.16 | -0.11 | -0.19 | -0.22 | -0.26 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.22 | 0.96 | -0.93 | 0.96 | -0.93 | 0.66 | -0.35 |
| 2023 | -0.72 | -0.90 | -2.61 | -0.90 | -2.61 | -1.03 | -1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 495% of the gross P&L (9% of the absolute contributions); top 10 names: 104%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.09% against 0.14%).
- Against the market: long side 1.83% a year (Sharpe 0.54), short side -1.68% (Sharpe -0.56; positive = its names lagged the market); long share 1287%. Raw: long 2.75%, short -2.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 939% | 1.34% | 1.12 | 0.24 |
| mid | -710% | -1.01% | -0.63 | 0.33 |
| high | -129% | -0.18% | -0.12 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONO@2018-08-02 | SONO | 0.368% | 258.9% | 477 |
| DXC@2017-04-03 | DXC | -0.342% | -240.6% | 423 |
| EXLS@2006-10-20 | EXLS | 0.317% | 222.6% | 434 |
| OVV@2020-01-27 | OVV | 0.307% | 216.1% | 396 |
| AMD@2004-01-02 | AMD | 0.273% | 192.0% | 424 |
| PMTC@2004-01-02 | PTC | -0.268% | -188.2% | 125 |
| FPTB@2004-01-02 | BANC | -0.266% | -186.8% | 303 |
| IBOC@2004-01-02 | IBOC | 0.260% | 182.8% | 417 |
| QLYS@2012-09-28 | QLYS | -0.254% | -178.7% | 480 |
| JWN@2004-01-02 | JWN | -0.247% | -173.8% | 113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-09 | SONO@2018-08-02 | SONO | 0.03509 | 16.5% | 0.5776% | 204.2% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00728 | 36.8% | 0.2680% | 94.8% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00486 | 49.9% | 0.2426% | 85.8% |  |
| 2022-02-11 | AMD@2004-01-02 | AMD | -0.02293 | -10.0% | 0.2295% | 81.1% |  |
| 2022-02-10 | IRBT@2005-11-09 | IRBT | -0.01491 | -14.3% | 0.2127% | 75.2% |  |
| 2023-08-03 | DXC@2017-04-03 | DXC | 0.00712 | -29.4% | -0.2096% | -74.1% |  |
| 2023-11-03 | BILL@2019-12-12 | BILL | 0.00815 | -25.2% | -0.2053% | -72.6% |  |
| 2022-11-09 | WWW@2004-01-02 | WWW | -0.00523 | -34.2% | 0.1791% | 63.3% |  |
| 2022-03-28 | SONO@2018-08-02 | SONO | -0.01262 | 14.1% | -0.1784% | -63.1% |  |
| 2023-02-21 | JWN@2004-01-02 | JWN | 0.02141 | -8.3% | -0.1778% | -62.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | -1.24 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **1,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
