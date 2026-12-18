# r2_fc1_growth_accel_sur__decay

Unscaled revenue acceleration decayed linearly to 0 over 60 sessions from the release (DECAY of D6: fresh news weighs most).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 10% / 20% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.90 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 8.4% |
| cost-model cost a year | 3.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 1.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 1.24 |
| residual Sharpe after momentum and reversal | 1.08 | 1.54 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 1.21 |
| rank IC x 100 | 0.45 | 0.66 |
| IC t-stat | 2.51 | 3.19 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.92 |
| Sharpe, gross, best-net half-life | 1.06 | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.62 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.08** | 0.07 | -0.06 | 0.08 |
| unsmoothed (h0) | 1.06 | 1.08 | 0.07 | -0.06 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.13 | 0.09 | -0.00 | 0.04 | -0.18 | 0.24 | 0.19 | -0.05 | 0.13 | -0.15 | -0.03 | -0.25 | -0.01 | -0.07 | 0.23 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 1.06 | 0.29% | 1.06% | 8.4% |
| 2 | -0.22 | 0.45 | -0.34% | 0.78% | 6.2% |
| 5 | -0.41 | 0.16 | -0.65% | 0.65% | 5.2% |
| 10 | -0.66 | -0.19 | -1.10% | 0.54% | 4.3% |
| 20 | -0.70 | -0.28 | -1.25% | 0.49% | 3.9% |
| 40 | -0.71 | -0.35 | -1.39% | 0.45% | 3.5% |
| 60 | -0.54 | -0.22 | -1.14% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.37 | 0.31 | 0.28 | 0.26 | 0.24 | 0.26 | 0.23 | 0.21 | 0.24 | 0.23 | 0.23 | 0.26 | 0.30 | 0.27 | 0.22 | 0.21 | 0.20 | 0.21 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.01 | 3.23 | 2.32 | 3.23 | 2.32 | 3.23 | 2.32 |
| 2023 | -0.12 | -1.06 | -1.90 | -1.06 | -1.90 | -1.06 | -1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: -44% of the gross P&L (10% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.46% against 1.60%).
- Against the market: long side 1.17% a year (Sharpe 0.89), short side 0.41% (Sharpe 0.31; positive = its names lagged the market); long share 74%. Raw: long 2.08%, short -0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.30% | 0.36 | 0.34 |
| mid | 17% | 0.27% | 0.29 | 0.34 |
| high | 64% | 1.03% | 1.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.174% | 10.9% | 417 |
| MARA@2014-07-28 | MARA | 0.144% | 9.0% | 421 |
| EVA@2015-04-29 | EVA | 0.127% | 8.0% | 348 |
| TMDX@2019-05-02 | TMDX | 0.126% | 7.9% | 456 |
| APLS@2017-11-09 | APLS | -0.126% | -7.9% | 341 |
| ARVN@2018-09-27 | ARVN | -0.124% | -7.7% | 454 |
| ARQT@2020-01-31 | ARQT | -0.121% | -7.6% | 168 |
| RXDX@2021-03-12 |  | -0.119% | -7.5% | 170 |
| CG@2012-05-03 | CG | 0.119% | 7.5% | 470 |
| YMAB@2018-09-21 | YMAB | 0.116% | 7.3% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00159 | 198.9% | 0.3164% | 10.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00114 | 165.7% | -0.1890% | -6.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00109 | 135.8% | -0.1485% | -4.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00116 | 118.4% | -0.1374% | -4.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00138 | 79.2% | 0.1094% | 3.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00087 | 124.8% | 0.1084% | 3.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00040 | 268.1% | 0.1068% | 3.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00127 | -83.1% | 0.1054% | 3.3% | yes |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00123 | 81.7% | 0.1008% | 3.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00110 | 87.5% | -0.0962% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.36 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
