# r2_ps2_rev_three_leg__leg_c

Diagnostic: minus the VWAP -> close leg alone, 2^(-j/2) over the 3 newest days (close panel, d = t-1).

Family PS, catalogue idea PS2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / -16% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.30 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 10.9% |
| cost-model cost a year | 3.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 1.13% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 1.17 |
| residual Sharpe after momentum and reversal | 0.93 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 1.13 |
| rank IC x 100 | -0.05 | 0.32 |
| IC t-stat | -0.21 | 0.65 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.61 |
| Sharpe, gross, best-net half-life | 0.36 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.93** | 0.03 | 0.40 | 0.39 |
| unsmoothed (h0) | 0.85 | 0.93 | 0.03 | 0.40 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.38 | -0.04 | 0.04 | -0.04 | 0.44 | -0.56 | -0.31 | -0.06 | -0.42 | 0.08 | 0.09 | -0.11 | 0.08 | -0.01 | 0.56 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.30 | 0.85 | -8.47% | 10.42% | 82.7% |
| 2 | -1.87 | 0.32 | -5.24% | 5.88% | 46.6% |
| 5 | -1.40 | 0.07 | -4.10% | 4.05% | 32.1% |
| 10 | -0.95 | 0.15 | -2.78% | 2.96% | 23.5% |
| 20 | -0.56 | 0.28 | -1.61% | 2.16% | 17.2% |
| 40 | -0.33 | 0.32 | -0.95% | 1.61% | 12.8% |
| 60 | -0.21 | 0.36 | -0.60% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.14 | -0.50 | -0.38 | -0.39 | -0.12 | -0.23 | -0.28 | -0.10 | -0.12 | -0.23 | -0.25 | -0.09 | -0.04 | 0.17 | 0.08 | -0.10 | -0.10 | 0.03 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.13 | 0.78 | -2.66 | 0.78 | -2.66 | 0.01 | -0.47 |
| 2023 | 0.02 | 1.05 | -4.59 | 1.05 | -4.59 | 0.93 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.93% against 2.19%).
- Against the market: long side 1.52% a year (Sharpe 1.02), short side 0.68% (Sharpe 0.51; positive = its names lagged the market); long share 69%. Raw: long 2.45%, short -0.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.04% | -0.03 | 0.34 |
| mid | 102% | 2.25% | 1.88 | 0.34 |
| high | -1% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.163% | 7.4% | 436 |
| MARA@2014-07-28 | MARA | -0.118% | -5.4% | 481 |
| AMC@2013-12-18 | AMC | -0.115% | -5.2% | 417 |
| EBIX@2004-01-02 | EBIX | -0.105% | -4.8% | 482 |
| KRTX@2019-06-28 | KRTX | 0.101% | 4.6% | 480 |
| XP@2019-12-11 | XP | 0.096% | 4.4% | 501 |
| CYTK@2004-04-29 | CYTK | -0.095% | -4.3% | 500 |
| BBBY@2004-01-02 | BBBY | -0.092% | -4.2% | 190 |
| FRC@2010-12-09 |  | -0.091% | -4.2% | 333 |
| COIN@2021-04-14 | COIN | -0.091% | -4.1% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00115 | 198.9% | 0.2296% | 5.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00101 | 165.7% | -0.1669% | -3.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00163 | 82.0% | 0.1337% | 3.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00048 | 259.7% | 0.1248% | 2.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00099 | 118.4% | -0.1167% | -2.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00117 | 82.5% | -0.0965% | -2.2% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00070 | 124.8% | 0.0870% | 2.0% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00125 | 67.7% | 0.0844% | 1.9% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00130 | -62.6% | 0.0812% | 1.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00101 | 75.9% | 0.0768% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | 0.23 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **5,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
