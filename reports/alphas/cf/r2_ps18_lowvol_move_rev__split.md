# r2_ps18_lowvol_move_rev__split

One book: thin-volume weights clip(1 - av, 0, 2) in the more liquid half, the mirror clip(1 + av, 0, 2) in the less liquid half, k = 3.

Family PS, catalogue idea PS18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 10% / 24% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.48 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 1.43% |
| beta to the equal-weighted market | 0.11 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 1.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 1.37 |
| residual Sharpe after momentum and reversal | 0.56 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 1.32 |
| rank IC x 100 | -0.04 | 0.61 |
| IC t-stat | -0.12 | 1.25 |
| P&L t-stat, gross, unsmoothed | 0.63 | 2.16 |
| Sharpe, gross, best-net half-life | 0.34 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.11 |
| best-net half-life | 60 | 2 |
| style R² | 0.77 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.56** | 0.03 | 0.71 | 0.73 |
| unsmoothed (h0) | 0.46 | 0.56 | 0.03 | 0.71 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.52 | 0.51 | 0.05 | 0.06 | -0.00 | 0.50 | -0.70 | -0.31 | 0.07 | -0.53 | 0.01 | -0.04 | -0.22 | -0.09 | 0.05 | 0.77 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.48 | 0.46 | -8.34% | 9.61% | 76.3% |
| 2 | -1.28 | 0.28 | -4.88% | 5.71% | 45.3% |
| 5 | -0.84 | 0.18 | -3.49% | 4.00% | 31.7% |
| 10 | -0.55 | 0.20 | -2.36% | 2.97% | 23.6% |
| 20 | -0.25 | 0.28 | -1.16% | 2.21% | 17.5% |
| 40 | -0.13 | 0.26 | -0.66% | 1.68% | 13.3% |
| 60 | -0.00 | 0.34 | -0.01% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.30 | -0.43 | -0.01 | -0.03 | -0.10 | -0.33 | -0.26 | -0.08 | -0.13 | -0.25 | -0.13 | -0.00 | 0.21 | 0.18 | -0.15 | -0.52 | -0.31 | 0.27 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.28 | -0.13 | -2.67 | -0.13 | -2.67 | -0.06 | -0.35 |
| 2023 | 0.20 | 1.32 | -2.31 | 1.32 | -2.31 | 0.92 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 59% of the gross P&L (10% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.12% against 1.53%).
- Against the market: long side 1.10% a year (Sharpe 0.59), short side 0.43% (Sharpe 0.26; positive = its names lagged the market); long share 72%. Raw: long 2.03%, short -0.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.03 | 0.36 |
| mid | 75% | 1.14% | 0.79 | 0.34 |
| high | 22% | 0.34% | 0.24 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.137% | 8.9% | 437 |
| MARA@2014-07-28 | MARA | -0.104% | -6.8% | 480 |
| TPIC@2016-07-22 | TPIC | 0.102% | 6.6% | 439 |
| EBIX@2004-01-02 | EBIX | -0.095% | -6.2% | 482 |
| RXDX@2021-03-12 |  | 0.093% | 6.1% | 178 |
| BBIO@2019-06-27 | BBIO | 0.092% | 6.0% | 501 |
| DMYI@2021-01-04 | IONQ | -0.090% | -5.9% | 415 |
| PRTA@2012-12-21 | PRTA | 0.081% | 5.3% | 501 |
| RUBI@2014-04-02 | MGNI | 0.079% | 5.2% | 501 |
| RNG@2013-09-27 | RNG | 0.078% | 5.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00098 | 198.9% | 0.1950% | 6.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00096 | 165.7% | 0.1593% | 5.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00113 | 135.8% | -0.1528% | -5.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00044 | 259.7% | 0.1146% | 3.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00110 | 82.0% | 0.0900% | 3.0% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | 0.00147 | -59.6% | -0.0876% | -2.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00104 | 79.2% | 0.0823% | 2.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00030 | 268.1% | 0.0806% | 2.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00113 | 67.7% | 0.0768% | 2.5% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00099 | 75.9% | 0.0747% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | 0.02 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **1,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
