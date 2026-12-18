# r2_fc1_growth_accel_sur__acc2_cfo

Two-quarter cash-flow acceleration: g - g[2], g = SD4(CFO) / assets[4]; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.62** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.71 / 1.40 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.40 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.90 |
| Sharpe, net, traded one session later | 0.99 |
| Sharpe, net of the cost model ($100M) | 0.52 |
| annual return, net of 5 bps | 1.63% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 1.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.62 | 1.70 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.32 | 1.20 |
| residual Sharpe after momentum and reversal | 1.71 | 2.01 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.49 |
| rank IC x 100 | 0.30 | 0.27 |
| IC t-stat | 2.05 | 1.82 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.66 |
| Sharpe, gross, best-net half-life | 1.40 | 1.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.98 | 1.02 |
| best-net half-life | 40 | 2 |
| style R² | 0.25 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.62 | **1.71** | 0.05 | -0.08 | 0.09 |
| unsmoothed (h0) | 1.32 | 1.40 | 0.04 | -0.08 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.13 | 0.05 | -0.04 | 0.03 | -0.11 | 0.31 | 0.10 | -0.15 | 0.22 | 0.03 | -0.01 | -0.19 | 0.08 | 0.05 | 0.25 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 1.32 | 0.51% | 1.05% | 8.4% |
| 2 | 0.90 | 1.62 | 1.28% | 0.79% | 6.3% |
| 5 | 0.88 | 1.49 | 1.32% | 0.67% | 5.3% |
| 10 | 0.92 | 1.43 | 1.37% | 0.51% | 4.0% |
| 20 | 0.89 | 1.36 | 1.36% | 0.47% | 3.7% |
| 40 | 0.98 | 1.40 | 1.63% | 0.44% | 3.5% |
| 60 | 0.75 | 1.13 | 1.33% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.28 | 0.27 | 0.28 | 0.26 | 0.27 | 0.28 | 0.32 | 0.30 | 0.29 | 0.25 | 0.23 | 0.16 | 0.13 | 0.14 | 0.08 | 0.10 | 0.11 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.37 | 0.81 | 0.13 | 0.72 | -0.17 | 0.81 | 0.42 |
| 2023 | 0.23 | 2.67 | 1.88 | 2.08 | 1.05 | 2.15 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.62

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 1.92% against 2.32%).
- Against the market: long side 0.69% a year (Sharpe 0.53), short side 1.62% (Sharpe 1.09; positive = its names lagged the market); long share 30%. Raw: long 1.60%, short 0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.24% | 0.27 | 0.34 |
| mid | 63% | 1.47% | 1.74 | 0.33 |
| high | 26% | 0.61% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.175% | 7.5% | 417 |
| YMAB@2018-09-21 | YMAB | -0.155% | -6.7% | 195 |
| APPY@2007-08-28 | RIOT | -0.152% | -6.5% | 398 |
| IMGN@2004-01-02 | IMGN | 0.123% | 5.3% | 203 |
| TGTX@2013-05-30 | TGTX | 0.116% | 5.0% | 390 |
| SNTA@2007-02-06 | MDGL | -0.111% | -4.8% | 478 |
| STPK@2020-10-08 | STEM | 0.099% | 4.3% | 322 |
| AEHR@2004-01-02 | AEHR | -0.095% | -4.1% | 442 |
| CCXI@2012-02-08 |  | 0.091% | 3.9% | 198 |
| TPTX@2019-04-17 |  | 0.090% | 3.9% | 157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00160 | 198.9% | 0.3184% | 6.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00077 | 268.1% | -0.2076% | -4.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00133 | 109.2% | 0.1448% | 3.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00085 | 135.8% | 0.1151% | 2.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00093 | 118.4% | 0.1097% | 2.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00107 | 97.0% | 0.1041% | 2.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00118 | 87.5% | -0.1035% | -2.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00117 | 81.8% | 0.0958% | 2.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00139 | 68.4% | 0.0954% | 2.1% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | -0.00208 | 43.8% | -0.0912% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.32

- Top 1% of name-days: 25% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.42% against 1.82%).
- Against the market: long side 1.11% a year (Sharpe 0.82), short side 0.70% (Sharpe 0.47; positive = its names lagged the market); long share 61%. Raw: long 2.02%, short -0.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.07% | -0.09 | 0.34 |
| mid | 65% | 1.18% | 1.39 | 0.33 |
| high | 39% | 0.72% | 0.92 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | -0.192% | -10.6% | 384 |
| RETA@2016-05-26 |  | 0.173% | 9.5% | 403 |
| YMAB@2018-09-21 | YMAB | -0.156% | -8.6% | 189 |
| TGTX@2013-05-30 | TGTX | 0.136% | 7.5% | 373 |
| SNTA@2007-02-06 | MDGL | -0.132% | -7.3% | 461 |
| CCXI@2012-02-08 |  | 0.125% | 6.9% | 193 |
| IMGN@2004-01-02 | IMGN | 0.119% | 6.5% | 196 |
| MARA@2014-07-28 | MARA | -0.117% | -6.4% | 421 |
| STPK@2020-10-08 | STEM | 0.104% | 5.7% | 310 |
| PTAC@2020-01-13 | PRCH | -0.093% | -5.1% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00159 | 198.9% | 0.3162% | 8.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00076 | 268.1% | -0.2051% | -5.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00180 | 109.2% | 0.1964% | 5.4% |  |
| 2023-02-09 | APP@2021-04-15 | APP | 0.00468 | 27.1% | 0.1265% | 3.5% |  |
| 2023-02-09 | FHC@2007-07-09 | VERU | -0.00502 | -22.6% | 0.1134% | 3.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00093 | 118.4% | 0.1106% | 3.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00081 | 135.8% | 0.1102% | 3.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00119 | 87.5% | -0.1044% | -2.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00108 | 97.0% | 0.1044% | 2.9% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00118 | 81.8% | 0.0968% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.39 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
