# r2_pa25_cluster_rel_rev

Minus the 60-session OU s-score of the gap between the stock's market residual e^mkt and its residual-correlation cluster's leave-one-out mean (clusters of ~12, frozen), half-life <= 15; bars to t-1.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.80% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.71 |
| residual Sharpe after momentum and reversal | 0.67 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.75 |
| rank IC x 100 | 0.12 | 0.08 |
| IC t-stat | 1.07 | 0.62 |
| P&L t-stat, gross, unsmoothed | 2.45 | 2.06 |
| Sharpe, gross, best-net half-life | 0.78 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.44 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.67** | -0.05 | 0.45 | 0.59 |
| unsmoothed (h0) | 0.98 | 0.67 | -0.05 | 0.45 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.00 | -0.11 | 0.06 | 0.24 | -0.33 | -0.42 | -0.07 | -0.33 | 0.18 | 0.26 | 0.17 | 0.17 | -0.06 | 0.44 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.98 | -3.31% | 5.24% | 41.6% |
| 2 | -0.25 | 0.92 | -0.56% | 2.38% | 18.9% |
| 5 | -0.03 | 0.83 | -0.07% | 1.61% | 12.7% |
| 10 | 0.11 | 0.78 | 0.23% | 1.16% | 9.2% |
| 20 | 0.05 | 0.52 | 0.11% | 0.81% | 6.4% |
| 40 | -0.09 | 0.26 | -0.23% | 0.62% | 4.9% |
| 60 | -0.18 | 0.13 | -0.47% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.07 | 0.04 | 0.07 | 0.08 | 0.04 | 0.02 | -0.00 | 0.03 | -0.01 | -0.08 | -0.05 | -0.10 | -0.05 | -0.05 | -0.07 | -0.11 | -0.12 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.84 | -1.12 | 2.84 | -1.12 | 2.50 | 1.56 |
| 2013 | -0.32 | -1.04 | -5.65 | -1.04 | -5.65 | -0.73 | -1.90 |
| 2014 | 0.11 | -0.09 | -3.63 | -0.09 | -3.63 | 0.63 | -0.25 |
| 2015 | 0.14 | 0.94 | -2.34 | 0.94 | -2.34 | -0.46 | -1.26 |
| 2016 | 0.28 | 0.79 | -2.40 | 0.79 | -2.40 | 1.84 | 1.03 |
| 2017 | 0.16 | 0.28 | -3.63 | 0.28 | -3.63 | 0.56 | -0.47 |
| 2018 | -0.11 | 0.54 | -3.09 | 0.54 | -3.09 | -0.59 | -1.52 |
| 2019 | 0.17 | 0.55 | -2.87 | 0.55 | -2.87 | 1.06 | 0.24 |
| 2020 | 0.46 | 2.46 | 1.27 | 2.46 | 1.27 | 1.22 | 0.89 |
| 2021 | -0.05 | 0.92 | -1.08 | 0.92 | -1.08 | 1.36 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.28% against 2.18%).
- Against the market: long side 1.00% a year (Sharpe 0.89), short side 1.18% (Sharpe 0.89; positive = its names lagged the market); long share 46%. Raw: long 8.88%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.72% | 0.71 | 0.34 |
| mid | 38% | 0.84% | 0.83 | 0.33 |
| high | 29% | 0.62% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HBAN@2004-01-02 | HBAN | 0.032% | 1.5% | 2002 |
| LL@2007-11-09 | LL | 0.032% | 1.5% | 1330 |
| PCR@2004-01-02 | TPC | 0.031% | 1.4% | 1780 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.4% | 1243 |
| AXSM@2015-11-19 | AXSM | 0.029% | 1.3% | 448 |
| ICHR@2016-12-09 | ICHR | 0.029% | 1.3% | 870 |
| OCN@2004-01-02 | OCN | 0.029% | 1.3% | 778 |
| LJPC@2004-01-02 | LJPC | 0.029% | 1.3% | 500 |
| TEX@2004-01-02 | TEX | 0.028% | 1.3% | 1937 |
| ROKU@2017-09-28 | ROKU | -0.028% | -1.3% | 487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00161 | 145.0% | 0.2341% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2157% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00178 | 99.8% | 0.1773% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00133 | 121.7% | 0.1622% | 0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00196 | 81.1% | -0.1588% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00121 | 130.0% | 0.1575% | 0.7% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00245 | 52.8% | -0.1295% | -0.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00135 | 92.5% | 0.1253% | 0.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00153 | 81.6% | -0.1248% | -0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00126 | 96.0% | -0.1205% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.15 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **45,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
