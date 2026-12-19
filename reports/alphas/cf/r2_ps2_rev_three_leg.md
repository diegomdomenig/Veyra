# r2_ps2_rev_three_leg

Sum over the 3 newest days (close panel, d = t-1) of 2^(-j/2) (0.5 a - b - 2c): a = overnight, b = open -> VWAP, c = VWAP -> close legs in sigma units (catalogue main).

Family PS, catalogue idea PS2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 10% / 2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.72 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 12.5% |
| cost-model cost a year | 4.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 1.17% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.49.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 1.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 1.62 |
| residual Sharpe after momentum and reversal | 1.20 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 1.57 |
| rank IC x 100 | 0.05 | 0.68 |
| IC t-stat | 0.18 | 1.21 |
| P&L t-stat, gross, unsmoothed | 1.32 | 2.09 |
| Sharpe, gross, best-net half-life | 0.30 | 1.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | 0.33 |
| best-net half-life | 40 | 2 |
| style R² | 0.46 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **1.20** | 0.04 | 0.51 | 0.53 |
| unsmoothed (h0) | 0.97 | 1.20 | 0.04 | 0.51 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.46 | 0.43 | 0.09 | -0.01 | -0.03 | 0.39 | -0.41 | -0.36 | 0.09 | -0.43 | 0.03 | 0.02 | -0.22 | -0.05 | 0.09 | 0.46 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.72 | 0.97 | -7.78% | 10.32% | 81.9% |
| 2 | -1.08 | 0.82 | -3.41% | 5.77% | 45.8% |
| 5 | -0.85 | 0.40 | -2.85% | 3.94% | 31.3% |
| 10 | -0.67 | 0.25 | -2.28% | 2.87% | 22.8% |
| 20 | -0.45 | 0.24 | -1.54% | 2.10% | 16.6% |
| 40 | -0.24 | 0.30 | -0.80% | 1.57% | 12.5% |
| 60 | -0.25 | 0.24 | -0.82% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | -0.34 | -0.04 | -0.20 | 0.04 | -0.28 | -0.31 | -0.27 | -0.17 | -0.35 | -0.29 | -0.26 | -0.04 | 0.14 | 0.26 | 0.05 | -0.01 | -0.16 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.14 | 0.89 | -2.17 | 0.89 | -2.17 | 0.08 | -0.42 |
| 2023 | -0.04 | 1.19 | -3.82 | 1.19 | -3.82 | 0.58 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 24% of the gross P&L (10% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.48% against 2.79%).
- Against the market: long side 1.86% a year (Sharpe 1.16), short side 0.93% (Sharpe 0.65; positive = its names lagged the market); long share 67%. Raw: long 2.78%, short 0.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.91% | 0.75 | 0.34 |
| mid | 63% | 1.76% | 1.37 | 0.33 |
| high | 4% | 0.12% | 0.09 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.187% | 6.7% | 436 |
| AMC@2013-12-18 | AMC | -0.120% | -4.3% | 417 |
| MARA@2014-07-28 | MARA | -0.102% | -3.7% | 481 |
| BLI@2004-01-02 | BIG | 0.092% | 3.3% | 461 |
| IMGN@2004-01-02 | IMGN | 0.089% | 3.2% | 210 |
| COIN@2021-04-14 | COIN | -0.089% | -3.2% | 438 |
| UPST@2020-12-16 | UPST | -0.083% | -3.0% | 501 |
| EBIX@2004-01-02 | EBIX | -0.082% | -2.9% | 482 |
| ITEK@2015-02-18 | RCKT | 0.081% | 2.9% | 501 |
| SHOP@2015-05-21 | SHOP | 0.080% | 2.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00112 | 198.9% | 0.2221% | 4.0% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00133 | 82.0% | 0.1086% | 2.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00041 | 259.7% | 0.1062% | 1.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00071 | 135.8% | 0.0971% | 1.8% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00115 | 82.5% | -0.0950% | -1.7% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00032 | 268.1% | 0.0867% | 1.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00127 | 67.7% | 0.0860% | 1.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00052 | 165.7% | -0.0859% | -1.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00104 | 81.7% | 0.0850% | 1.5% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00135 | -56.7% | 0.0764% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.16 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **5,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
