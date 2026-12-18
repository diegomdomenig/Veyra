# r2_fc10_cash_vs_accrual_growth__fcf

Free cash flow in place of CFO: SUR((2 x (cfo_q - capex_q) - net_income_q) / assets[1]); held 60 sessions (FC10 d).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.03 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 6.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 6.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.81 |
| residual Sharpe after momentum and reversal | 0.85 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.94 |
| rank IC x 100 | 0.41 | 0.40 |
| IC t-stat | 6.26 | 5.99 |
| P&L t-stat, gross, unsmoothed | 2.89 | 2.64 |
| Sharpe, gross, best-net half-life | 0.66 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.85** | 0.04 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.89 | 0.85 | 0.04 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.03 | -0.03 | -0.00 | -0.07 | 0.16 | -0.07 | -0.05 | 0.05 | -0.01 | -0.00 | 0.03 | 0.00 | 0.07 | 0.07 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.89 | -0.16% | 1.02% | 8.1% |
| 2 | -0.23 | 0.59 | -0.28% | 0.75% | 6.0% |
| 5 | -0.14 | 0.58 | -0.17% | 0.63% | 5.0% |
| 10 | -0.11 | 0.47 | -0.13% | 0.48% | 3.8% |
| 20 | 0.05 | 0.57 | 0.06% | 0.43% | 3.4% |
| 40 | 0.20 | 0.67 | 0.26% | 0.39% | 3.1% |
| 60 | 0.21 | 0.66 | 0.28% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.30 | 0.24 | 0.23 | 0.21 | 0.20 | 0.19 | 0.20 | 0.21 | 0.21 | 0.21 | 0.18 | 0.20 | 0.21 | 0.22 | 0.22 | 0.21 | 0.20 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.14 | 0.29 | 1.14 | 0.29 | 2.54 | 2.06 |
| 2013 | 0.18 | 0.18 | -1.12 | 0.18 | -1.12 | 0.08 | -0.48 |
| 2014 | 0.41 | 1.49 | 0.31 | 1.49 | 0.31 | 0.42 | -0.16 |
| 2015 | 0.43 | 1.05 | -0.14 | 1.05 | -0.14 | 0.24 | -0.26 |
| 2016 | 0.62 | 1.90 | 0.83 | 1.90 | 0.83 | 1.05 | 0.55 |
| 2017 | 0.61 | 1.68 | 0.45 | 1.68 | 0.45 | 1.45 | 0.98 |
| 2018 | 0.67 | 2.69 | 1.54 | 2.69 | 1.54 | 2.36 | 1.87 |
| 2019 | 0.09 | 0.61 | -0.56 | 0.61 | -0.56 | -0.17 | -0.66 |
| 2020 | -0.16 | -1.96 | -2.68 | -1.96 | -2.68 | -2.42 | -2.75 |
| 2021 | 0.73 | 1.99 | 1.03 | 1.99 | 1.03 | 2.72 | 2.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.23% against 1.11%).
- Against the market: long side 1.04% a year (Sharpe 0.96), short side 0.06% (Sharpe 0.06; positive = its names lagged the market); long share 94%. Raw: long 8.91%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.35% | 0.52 | 0.30 |
| mid | 20% | 0.22% | 0.30 | 0.31 |
| high | 48% | 0.53% | 0.68 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.073% | -6.6% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.066% | 5.9% | 878 |
| EBAY@2004-01-02 | EBAY | -0.043% | -3.9% | 2344 |
| TSRO@2012-06-28 |  | -0.038% | -3.5% | 1026 |
| X@2004-01-02 | X | 0.038% | 3.4% | 2263 |
| FLGT@2016-09-29 | FLGT | -0.035% | -3.2% | 402 |
| LUV@2004-01-02 | LUV | -0.033% | -2.9% | 2347 |
| GMCR@2004-01-02 |  | 0.032% | 2.9% | 778 |
| PVH@2004-01-02 | PVH | -0.031% | -2.8% | 2274 |
| CRS@2004-01-02 | CRS | 0.031% | 2.8% | 2074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00280 | 103.9% | -0.2907% | -2.6% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01419 | 18.5% | 0.2632% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00212 | 112.4% | 0.2378% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.2002% | -1.8% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00383 | -49.1% | -0.1884% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00139 | 134.8% | -0.1876% | -1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00146 | 121.7% | -0.1781% | -1.6% |  |
| 2012-07-06 | INFA@2004-01-02 | INFA | -0.00617 | -27.6% | 0.1705% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1643% | 1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00139 | 114.4% | 0.1595% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.34 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **47,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
