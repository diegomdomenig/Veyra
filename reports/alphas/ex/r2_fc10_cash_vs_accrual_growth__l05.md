# r2_fc10_cash_vs_accrual_growth__l05

SUR of y = cfo_q + 0.5 x (cfo_q - net_income_q), over assets[1]: less weight on the accrual part (plateau check); held 60 sessions.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.27 |
| IC t-stat (Newey-West, 10 lags) | 6.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 6.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.54 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.69 |
| residual Sharpe after momentum and reversal | 0.73 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.80 |
| rank IC x 100 | 0.44 | 0.44 |
| IC t-stat | 6.76 | 6.49 |
| P&L t-stat, gross, unsmoothed | 2.54 | 2.21 |
| Sharpe, gross, best-net half-life | 0.55 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.17 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.73** | 0.09 | 0.00 | 0.11 |
| unsmoothed (h0) | 0.81 | 0.73 | 0.09 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | -0.00 | -0.02 | -0.01 | -0.13 | 0.35 | -0.01 | 0.07 | 0.07 | -0.07 | -0.09 | -0.04 | -0.07 | 0.19 | 0.17 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.81 | -0.26% | 1.02% | 8.1% |
| 2 | -0.28 | 0.54 | -0.34% | 0.76% | 6.0% |
| 5 | -0.20 | 0.51 | -0.25% | 0.63% | 5.0% |
| 10 | -0.16 | 0.43 | -0.20% | 0.48% | 3.8% |
| 20 | -0.02 | 0.51 | -0.03% | 0.43% | 3.4% |
| 40 | 0.07 | 0.55 | 0.09% | 0.39% | 3.1% |
| 60 | 0.04 | 0.50 | 0.06% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.34 | 0.30 | 0.28 | 0.28 | 0.27 | 0.26 | 0.27 | 0.28 | 0.28 | 0.28 | 0.26 | 0.28 | 0.28 | 0.27 | 0.29 | 0.28 | 0.26 | 0.26 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 1.78 | 0.88 | 1.78 | 0.88 | 2.71 | 2.19 |
| 2013 | 0.23 | 0.16 | -1.26 | 0.16 | -1.26 | 0.72 | 0.07 |
| 2014 | 0.47 | 1.30 | 0.08 | 1.30 | 0.08 | 0.20 | -0.41 |
| 2015 | 0.61 | 1.97 | 0.68 | 1.97 | 0.68 | 1.15 | 0.55 |
| 2016 | 0.65 | 1.48 | 0.31 | 1.48 | 0.31 | 0.50 | -0.07 |
| 2017 | 0.54 | 0.86 | -0.31 | 0.86 | -0.31 | 0.93 | 0.47 |
| 2018 | 0.64 | 2.51 | 1.32 | 2.51 | 1.32 | 1.91 | 1.37 |
| 2019 | 0.03 | -0.01 | -1.31 | -0.01 | -1.31 | -0.68 | -1.23 |
| 2020 | -0.18 | -1.99 | -2.63 | -1.99 | -2.63 | -2.47 | -2.81 |
| 2021 | 0.74 | 2.44 | 1.48 | 2.44 | 1.48 | 2.46 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.12% against 1.01%).
- Against the market: long side 0.68% a year (Sharpe 0.66), short side 0.33% (Sharpe 0.33; positive = its names lagged the market); long share 67%. Raw: long 8.55%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.39% | 0.59 | 0.29 |
| mid | 21% | 0.21% | 0.30 | 0.32 |
| high | 40% | 0.41% | 0.52 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -6.2% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.053% | 5.2% | 878 |
| TSRO@2012-06-28 |  | -0.039% | -3.8% | 1026 |
| ANR@2005-02-15 | ANR | 0.038% | 3.7% | 503 |
| EBAY@2004-01-02 | EBAY | -0.036% | -3.5% | 2344 |
| FLGT@2016-09-29 | FLGT | -0.033% | -3.3% | 403 |
| CD@2004-01-02 | CAR | -0.033% | -3.3% | 2172 |
| CONN@2004-01-02 | CONN | 0.032% | 3.2% | 1466 |
| PRTA@2012-12-21 | PRTA | -0.032% | -3.2% | 1519 |
| SCHL@2004-01-02 | SCHL | 0.030% | 3.0% | 2216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00268 | 103.9% | -0.2786% | -2.7% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01333 | 18.5% | 0.2473% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1885% | -1.9% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00369 | -49.1% | -0.1814% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1620% | -1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00104 | 151.2% | 0.1574% | 1.6% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00327 | -42.8% | 0.1401% | 1.4% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01488 | 9.3% | 0.1381% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1256% | -1.2% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.00316 | 37.2% | -0.1177% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.45 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **48,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
