# r2_pa60_ll_dimson_multilag__ctrl_l1_1530

Control: the 15:30 lag-1 term alone, b_1 x the aggregate's return from the close of t-1 to 15:30 of t (industry + cluster, b_1 from the lags 1-4 fit).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.21 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 11% / 28% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.51 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -3.98 |
| annual return, net of 5 bps | -2.06% |
| daily turnover | 17.6% |
| cost-model cost a year | 7.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.76 |
| residual Sharpe after momentum and reversal | 1.15 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 0.81 |
| rank IC x 100 | 0.17 | 0.12 |
| IC t-stat | 1.46 | 0.87 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.10 |
| Sharpe, gross, best-net half-life | 0.25 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.24 | -1.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **1.15** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.13 | 1.15 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.10 | -0.09 | 0.15 | -0.00 | -0.04 | 0.05 | -0.05 | -0.04 | -0.10 | -0.06 | 0.08 | -0.05 | -0.02 | 0.08 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.51 | 1.13 | -15.26% | 16.50% | 131.0% |
| 2 | -6.72 | 0.63 | -9.55% | 10.19% | 80.9% |
| 5 | -4.71 | 0.12 | -6.97% | 6.90% | 54.8% |
| 10 | -3.67 | -0.15 | -5.49% | 5.01% | 39.8% |
| 20 | -2.81 | -0.27 | -4.22% | 3.57% | 28.3% |
| 40 | -1.78 | 0.03 | -2.81% | 2.60% | 20.6% |
| 60 | -1.24 | 0.25 | -2.06% | 2.22% | 17.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.07 | -0.01 | -0.18 | -0.08 | 0.03 | -0.06 | 0.06 | 0.10 | -0.07 | -0.22 | 0.13 | 0.04 | -0.14 | 0.10 | -0.08 | -0.20 | -0.04 | 0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.20 | 0.63 | -11.26 | 0.63 | -11.26 | -0.04 | -1.38 |
| 2023 | 0.14 | 1.68 | -11.82 | 1.68 | -11.82 | 0.61 | -1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 83% of the gross P&L (11% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 1.54% against 1.49%).
- Against the market: long side 0.28% a year (Sharpe 0.26), short side 1.22% (Sharpe 1.12; positive = its names lagged the market); long share 19%. Raw: long 1.20%, short 0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.26% | 0.29 | 0.33 |
| mid | 41% | 0.61% | 0.73 | 0.32 |
| high | 41% | 0.62% | 0.72 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QTRX@2017-12-07 | QTRX | 0.130% | 8.7% | 501 |
| CHGG@2013-11-13 | CHGG | -0.110% | -7.4% | 501 |
| RKT@2020-08-06 | RKT | 0.108% | 7.2% | 470 |
| BBBY@2004-01-02 | BBBY | -0.107% | -7.2% | 185 |
| BBIO@2019-06-27 | BBIO | 0.104% | 7.0% | 480 |
| CDLX@2018-02-09 | CDLX | 0.100% | 6.7% | 231 |
| MRVI@2020-11-20 | MRVI | 0.099% | 6.7% | 381 |
| LMND@2020-07-02 | LMND | -0.099% | -6.7% | 471 |
| NEO@2012-12-10 | NEO | 0.098% | 6.6% | 501 |
| BOOM@2004-01-02 | BOOM | 0.092% | 6.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00170 | 93.9% | 0.1595% | 5.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00067 | 198.9% | -0.1336% | -4.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00124 | 81.7% | 0.1016% | 3.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00107 | 87.5% | -0.0933% | -3.1% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00107 | 75.9% | -0.0811% | -2.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00099 | -80.6% | 0.0798% | 2.7% | yes |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00097 | 79.2% | 0.0766% | 2.6% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00094 | -80.4% | 0.0756% | 2.6% | yes |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00166 | -44.3% | 0.0736% | 2.5% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | -0.00162 | -44.7% | 0.0724% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.01 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **7,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
