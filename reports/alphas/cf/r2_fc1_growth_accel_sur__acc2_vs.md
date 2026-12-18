# r2_fc1_growth_accel_sur__acc2_vs

__acc2 sized by inverse volatility.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.63** |
| Sharpe, gross, unsmoothed | 1.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.74 / 1.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 9% / -0% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.73 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.82 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.63 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.63 | 1.21 |
| residual Sharpe after momentum and reversal | 1.74 | 1.58 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.23 |
| rank IC x 100 | 0.48 | 0.66 |
| IC t-stat | 2.27 | 2.55 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.75 |
| Sharpe, gross, best-net half-life | 1.63 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.82 | 0.68 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.63 | **1.74** | 0.08 | -0.09 | 0.14 |
| unsmoothed (h0) | 1.63 | 1.74 | 0.08 | -0.09 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.19 | 0.08 | -0.01 | 0.16 | -0.17 | 0.28 | 0.23 | -0.20 | 0.17 | -0.03 | -0.08 | -0.31 | -0.07 | -0.08 | 0.34 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.82 | 1.63 | 1.29% | 1.02% | 8.1% |
| 2 | 0.44 | 1.01 | 0.73% | 0.68% | 5.4% |
| 5 | 0.32 | 0.79 | 0.54% | 0.56% | 4.5% |
| 10 | 0.46 | 0.87 | 0.78% | 0.46% | 3.7% |
| 20 | 0.34 | 0.73 | 0.60% | 0.43% | 3.4% |
| 40 | 0.10 | 0.44 | 0.18% | 0.41% | 3.2% |
| 60 | -0.06 | 0.27 | -0.12% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.43 | 0.41 | 0.40 | 0.36 | 0.39 | 0.37 | 0.32 | 0.28 | 0.31 | 0.34 | 0.35 | 0.37 | 0.37 | 0.37 | 0.37 | 0.38 | 0.36 | 0.39 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.07 | 3.98 | 3.18 | 3.98 | 3.18 | 3.98 | 3.18 |
| 2023 | -0.13 | -1.07 | -1.95 | -1.07 | -1.95 | -1.07 | -1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.63

- Top 1% of name-days: 32% of the gross P&L (9% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 2.56% against 2.56%).
- Against the market: long side 1.96% a year (Sharpe 1.02), short side 0.55% (Sharpe 0.34; positive = its names lagged the market); long share 78%. Raw: long 2.88%, short -0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.28% | 0.40 | 0.31 |
| mid | 29% | 0.73% | 0.89 | 0.33 |
| high | 60% | 1.54% | 1.71 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RXDX@2021-03-12 |  | -0.110% | -4.3% | 170 |
| PRAA@2004-01-02 | PRAA | 0.098% | 3.8% | 457 |
| KYMR@2020-08-21 | KYMR | -0.081% | -3.1% | 290 |
| RETA@2016-05-26 |  | 0.076% | 3.0% | 401 |
| PFG@2004-01-02 | PFG | 0.075% | 2.9% | 471 |
| MBI@2004-01-02 | MBI | 0.071% | 2.8% | 454 |
| ALEC@2019-02-07 | ALEC | -0.067% | -2.6% | 452 |
| RVNC@2014-02-06 | RVNC | -0.066% | -2.6% | 458 |
| UBNT@2011-10-14 | UI | -0.066% | -2.6% | 458 |
| RLI@2004-01-02 | RLI | 0.066% | 2.6% | 473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00085 | 165.7% | -0.1400% | -2.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00060 | 198.9% | 0.1190% | 2.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00038 | 268.1% | 0.1027% | 2.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00096 | 81.8% | 0.0785% | 1.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00098 | 79.2% | 0.0775% | 1.5% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00152 | 49.3% | -0.0750% | -1.5% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | -0.00103 | -70.5% | 0.0728% | 1.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00081 | 87.5% | -0.0706% | -1.4% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00115 | -60.9% | -0.0699% | -1.4% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00097 | 69.7% | -0.0680% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.49 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **2,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
