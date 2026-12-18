# r2_pa26_sparse_basket_coint__blend_1530

Equal blend of the cross-sectional ranks of __1530 (the spread level) and __d5_1530 (its 5-session change).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.72** |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.72 / 1.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.81 / 1.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / 10% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.83 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.72 | 1.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.72 | 1.63 |
| residual Sharpe after momentum and reversal | 1.72 | 1.63 |
| Sharpe, gross, returns clipped at ±30% | 1.81 | 1.70 |
| rank IC x 100 | 0.25 | 0.22 |
| IC t-stat | 2.26 | 1.93 |
| P&L t-stat, gross, unsmoothed | 3.97 | 3.93 |
| Sharpe, gross, best-net half-life | 0.62 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.53 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.72 | **1.72** | -0.07 | 0.33 | 0.45 |
| unsmoothed (h0) | 1.72 | 1.72 | -0.07 | 0.33 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.22 | -0.06 | -0.07 | 0.06 | 0.14 | -0.61 | -0.17 | -0.18 | -0.35 | 0.23 | 0.26 | 0.18 | 0.18 | -0.14 | 0.53 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | 1.72 | -3.44% | 6.44% | 51.1% |
| 2 | -0.66 | 1.19 | -1.24% | 3.23% | 25.6% |
| 5 | -0.27 | 1.02 | -0.49% | 2.10% | 16.6% |
| 10 | -0.12 | 0.81 | -0.21% | 1.43% | 11.4% |
| 20 | -0.03 | 0.62 | -0.06% | 0.99% | 7.9% |
| 40 | -0.21 | 0.24 | -0.45% | 0.72% | 5.7% |
| 60 | -0.19 | 0.20 | -0.43% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.06 | -0.06 | -0.07 | -0.13 | -0.10 | -0.08 | -0.03 | -0.09 | -0.08 | -0.07 | -0.05 | -0.10 | -0.07 | -0.09 | -0.10 | -0.09 | -0.17 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 3.25 | -1.56 | 3.25 | -1.56 | 2.44 | 1.74 |
| 2013 | 0.23 | 1.93 | -4.45 | 1.93 | -4.45 | 0.75 | -0.25 |
| 2014 | 0.36 | 1.72 | -3.18 | 1.72 | -3.18 | 0.77 | -0.06 |
| 2015 | 0.16 | 0.94 | -4.28 | 0.94 | -4.28 | -0.71 | -1.50 |
| 2016 | 0.48 | 3.11 | -1.32 | 3.11 | -1.32 | 1.73 | 0.93 |
| 2017 | 0.53 | 2.98 | -3.12 | 2.98 | -3.12 | -0.16 | -1.08 |
| 2018 | 0.05 | 1.33 | -3.63 | 1.33 | -3.63 | -1.08 | -1.87 |
| 2019 | -0.03 | -0.37 | -4.86 | -0.37 | -4.86 | -0.13 | -0.82 |
| 2020 | 0.41 | 2.58 | 0.77 | 2.58 | 0.77 | 1.06 | 0.68 |
| 2021 | -0.13 | 1.30 | -1.38 | 1.30 | -1.38 | 1.02 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.72

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.81 (return a year 3.32% against 3.25%).
- Against the market: long side 1.79% a year (Sharpe 1.57), short side 1.46% (Sharpe 1.21; positive = its names lagged the market); long share 55%. Raw: long 9.68%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.35% | 1.27 | 0.30 |
| mid | 32% | 1.05% | 1.08 | 0.34 |
| high | 26% | 0.85% | 1.00 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETQ@2017-07-21 | PETQ | 0.050% | 1.5% | 651 |
| BRY@2018-07-26 | BRY | -0.048% | -1.5% | 38 |
| CUB@2004-01-02 | CUB | 0.048% | 1.5% | 1581 |
| AEIS@2004-01-02 | AEIS | 0.045% | 1.4% | 2053 |
| VCYT@2013-10-30 | VCYT | 0.041% | 1.2% | 616 |
| AVLR@2018-06-15 | AVLR | 0.041% | 1.2% | 618 |
| BMI@2004-01-02 | BMI | 0.039% | 1.2% | 1839 |
| PRNB@2018-09-14 |  | 0.038% | 1.2% | 98 |
| ACLS@2004-01-02 | ACLS | 0.038% | 1.2% | 667 |
| ROLL@2005-08-10 | ROLL | 0.038% | 1.2% | 1596 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00113 | 281.1% | -0.3168% | -1.0% |  |
| 2020-04-06 | CUB@2004-01-02 | CUB | 0.01670 | 16.7% | 0.2795% | 0.9% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00456 | 57.4% | 0.2619% | 0.8% |  |
| 2020-03-24 | HIBB@2004-01-02 | HIBB | 0.00816 | 31.2% | 0.2547% | 0.8% |  |
| 2020-04-06 | MYGN@2004-01-02 | MYGN | -0.01008 | 25.2% | -0.2537% | -0.8% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00771 | 32.4% | 0.2495% | 0.8% |  |
| 2020-03-24 | VNE@2018-07-02 | VNE | 0.00750 | 31.3% | 0.2349% | 0.7% |  |
| 2020-04-06 | AQUA@2017-11-02 | AQUA | -0.01618 | 14.2% | -0.2289% | -0.7% |  |
| 2020-04-06 | ELF@2016-09-22 | ELF | 0.01479 | 15.5% | 0.2288% | 0.7% |  |
| 2020-03-19 | WHD@2018-02-08 | WHD | 0.00574 | 39.6% | 0.2274% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.13 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **61,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
