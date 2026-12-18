# r2_nw8_soft_news_reversal__listonly_hold21_vsall

Minus z[k] of LIST-only moves (|z[k]| >= 1) held flat 21 sessions, against every other name at 0 (event study: reverts through k+22).

Family NW, catalogue idea NW8; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.04 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.92 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 16% / 15% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / 1.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 1.12 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | 0.40 | 0.50 |
| residual Sharpe after momentum and reversal | 1.04 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 1.12 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 0.28 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.81 |
| Sharpe, gross, best-net half-life | 0.93 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.78 |
| best-net half-life | 40 | 40 |
| style R² | 0.35 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.95 | **1.04** | -0.11 | 0.11 | 0.13 |
| unsmoothed (h0) | 0.40 | 0.36 | -0.02 | 0.29 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.21 | -0.06 | 0.05 | -0.03 | 0.14 | -0.48 | -0.12 | 0.15 | -0.34 | -0.05 | -0.08 | -0.06 | -0.10 | 0.04 | 0.35 | 1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.40 | -1.49% | 2.26% | 17.9% |
| 2 | -0.13 | 0.64 | -0.30% | 1.57% | 12.4% |
| 5 | 0.18 | 0.87 | 0.40% | 1.29% | 10.2% |
| 10 | 0.34 | 0.95 | 0.71% | 1.04% | 8.2% |
| 20 | 0.42 | 0.94 | 0.84% | 0.79% | 6.3% |
| 40 | 0.49 | 0.93 | 0.98% | 0.62% | 4.9% |
| 60 | 0.30 | 0.71 | 0.59% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.20 | 0.15 | 0.19 | 0.36 | 0.37 | 0.30 | 0.22 | 0.23 | 0.20 | 0.20 | 0.22 | 0.09 | -0.02 | 0.02 | 0.18 | 0.21 | 0.18 | 0.17 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.36 | 0.68 | 0.13 | -0.40 | -1.33 | 1.01 | 0.61 |
| 2023 | 0.49 | 1.34 | 0.63 | 1.34 | 0.30 | 0.84 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.95

- Top 1% of name-days: 41% of the gross P&L (16% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.85% against 1.99%).
- Against the market: long side 0.59% a year (Sharpe 0.26), short side 1.44% (Sharpe 0.81; positive = its names lagged the market); long share 29%. Raw: long 1.50%, short 0.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.17% | -0.15 | 0.28 |
| mid | 55% | 1.10% | 1.03 | 0.30 |
| high | 53% | 1.06% | 0.76 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.320% | -16.1% | 481 |
| IMGN@2004-01-02 | IMGN | 0.237% | 11.9% | 210 |
| RETA@2016-05-26 |  | 0.199% | 10.0% | 439 |
| SI@2019-11-07 | SI | 0.186% | 9.3% | 314 |
| TGTX@2013-05-30 | TGTX | 0.146% | 7.3% | 416 |
| PACB@2010-10-27 | PACB | -0.140% | -7.0% | 458 |
| VRX@2004-01-02 | BHC | 0.139% | 6.9% | 478 |
| CENX@2004-01-02 | CENX | -0.138% | -6.9% | 480 |
| TDS@2004-01-02 | TDS | -0.134% | -6.7% | 501 |
| AEHR@2004-01-02 | AEHR | 0.130% | 6.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00316 | 135.8% | 0.4296% | 10.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00141 | 198.9% | 0.2808% | 7.1% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00258 | 81.8% | -0.2111% | -5.3% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00327 | -57.7% | 0.1887% | 4.8% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00229 | 81.7% | -0.1869% | -4.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00198 | 93.9% | 0.1861% | 4.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00191 | 87.8% | -0.1677% | -4.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00167 | 99.7% | -0.1662% | -4.2% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00177 | 82.0% | 0.1454% | 3.7% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | 0.00272 | 51.9% | 0.1413% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -63% of the gross P&L (19% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.94% against 1.02%).
- Against the market: long side 1.06% a year (Sharpe 0.39), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 1.98%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.27% | -0.21 | 0.27 |
| mid | 115% | 1.17% | 0.84 | 0.29 |
| high | 12% | 0.12% | 0.07 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.348% | 34.3% | 439 |
| MSTR@2004-01-02 | MSTR | -0.343% | -33.7% | 501 |
| CVNA@2017-04-28 | CVNA | -0.334% | -32.9% | 481 |
| TGTX@2013-05-30 | TGTX | 0.244% | 24.0% | 416 |
| COIN@2021-04-14 | COIN | 0.192% | 18.9% | 438 |
| ASAN@2020-09-30 | ASAN | 0.186% | 18.4% | 501 |
| IMGN@2004-01-02 | IMGN | 0.178% | 17.6% | 210 |
| UPST@2020-12-16 | UPST | 0.174% | 17.1% | 501 |
| ACMR@2017-11-03 | ACMR | 0.162% | 16.0% | 501 |
| AEHR@2004-01-02 | AEHR | 0.161% | 15.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00382 | 198.9% | 0.7594% | 37.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00224 | 135.8% | 0.3039% | 15.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00322 | 82.5% | -0.2655% | -13.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00284 | 81.8% | -0.2325% | -11.5% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00308 | 68.5% | 0.2106% | 10.4% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00332 | -57.7% | 0.1916% | 9.5% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00300 | -61.5% | 0.1845% | 9.1% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00275 | 66.3% | 0.1825% | 9.0% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00308 | 57.7% | 0.1779% | 8.8% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | 0.00339 | 51.9% | 0.1757% | 8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.04 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **4,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
