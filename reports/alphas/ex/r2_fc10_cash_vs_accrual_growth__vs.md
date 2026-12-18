# r2_fc10_cash_vs_accrual_growth__vs

The main score sized by inverse volatility.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 6.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 6.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.78 |
| residual Sharpe after momentum and reversal | 0.82 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.84 |
| rank IC x 100 | 0.39 | 0.38 |
| IC t-stat | 6.31 | 5.93 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.56 |
| Sharpe, gross, best-net half-life | 0.59 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.82** | 0.04 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.87 | 0.82 | 0.04 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.03 | -0.03 | 0.01 | -0.14 | 0.20 | -0.01 | -0.01 | 0.05 | 0.00 | -0.04 | 0.02 | -0.03 | 0.08 | 0.08 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.87 | -0.45% | 1.06% | 8.4% |
| 2 | -0.50 | 0.59 | -0.49% | 0.81% | 6.4% |
| 5 | -0.39 | 0.58 | -0.37% | 0.68% | 5.4% |
| 10 | -0.37 | 0.43 | -0.36% | 0.53% | 4.2% |
| 20 | -0.23 | 0.51 | -0.23% | 0.48% | 3.8% |
| 40 | -0.09 | 0.59 | -0.09% | 0.43% | 3.4% |
| 60 | -0.06 | 0.59 | -0.06% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.28 | 0.24 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.23 | 0.23 | 0.23 | 0.21 | 0.23 | 0.23 | 0.22 | 0.24 | 0.23 | 0.21 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.01 | -0.07 | 1.01 | -0.07 | 1.85 | 1.19 |
| 2013 | 0.23 | 0.64 | -1.12 | 0.64 | -1.12 | 1.40 | 0.51 |
| 2014 | 0.40 | 2.07 | 0.40 | 2.07 | 0.40 | 0.97 | 0.15 |
| 2015 | 0.44 | 1.50 | -0.29 | 1.50 | -0.29 | 1.25 | 0.47 |
| 2016 | 0.63 | 2.01 | 0.54 | 2.01 | 0.54 | 1.38 | 0.56 |
| 2017 | 0.46 | 0.91 | -0.71 | 0.91 | -0.71 | 0.50 | -0.16 |
| 2018 | 0.58 | 2.31 | 0.82 | 2.31 | 0.82 | 2.02 | 1.30 |
| 2019 | 0.09 | 0.17 | -1.52 | 0.17 | -1.52 | -1.41 | -2.14 |
| 2020 | -0.16 | -2.09 | -2.94 | -2.09 | -2.94 | -2.71 | -3.15 |
| 2021 | 0.63 | 2.91 | 1.60 | 2.91 | 1.60 | 3.20 | 2.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: -5% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 0.90% against 0.86%).
- Against the market: long side 0.56% a year (Sharpe 0.36), short side 0.30% (Sharpe 0.20; positive = its names lagged the market); long share 65%. Raw: long 8.43%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.27% | 0.52 | 0.28 |
| mid | 33% | 0.29% | 0.52 | 0.31 |
| high | 35% | 0.30% | 0.47 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EBAY@2004-01-02 | EBAY | -0.038% | -4.4% | 2344 |
| NVAX@2004-01-02 | NVAX | 0.026% | 3.1% | 878 |
| SCHL@2004-01-02 | SCHL | 0.026% | 3.1% | 2216 |
| ADM@2004-01-02 | ADM | 0.026% | 3.0% | 2299 |
| VAL@2004-01-02 |  | 0.024% | 2.8% | 1285 |
| LUV@2004-01-02 | LUV | -0.024% | -2.8% | 2347 |
| GPS@2004-01-02 | GPS | -0.024% | -2.7% | 2332 |
| TIF@2004-01-02 |  | 0.023% | 2.7% | 2008 |
| ITCI@2014-01-31 | ITCI | -0.023% | -2.6% | 1441 |
| SLE@2004-01-02 |  | 0.023% | 2.6% | 558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.00850 | 18.5% | 0.1575% | 1.8% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00309 | -49.1% | -0.1517% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00074 | 171.6% | -0.1275% | -1.5% |  |
| 2012-02-17 | HNZ@2004-01-02 | HNZ | -0.02357 | 4.5% | -0.1072% | -1.2% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | -0.00551 | -18.8% | 0.1035% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00052 | 193.5% | -0.1003% | -1.2% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00155 | 62.9% | 0.0976% | 1.1% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | 0.00648 | 15.1% | 0.0976% | 1.1% |  |
| 2012-07-24 | DV@2004-01-02 | DV | -0.00389 | -24.5% | 0.0954% | 1.1% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.00878 | 10.6% | -0.0935% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.39 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **47,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
