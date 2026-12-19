# r2_pa32_fresh_divergence__exj

PA32 leaving out pairs with a JUMP day on either leg in the last 5 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 104% / 11% / -8% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.58 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.54 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.21% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.50 |
| residual Sharpe after momentum and reversal | 0.54 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.51 |
| rank IC x 100 | -0.20 | -0.22 |
| IC t-stat | -1.58 | -1.46 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.44 |
| Sharpe, gross, best-net half-life | 0.09 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.74 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.54** | -0.32 | 0.41 | 0.70 |
| unsmoothed (h0) | 0.56 | 0.54 | -0.32 | 0.41 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.30 | -0.09 | -0.09 | 0.07 | 0.16 | -0.72 | -0.27 | -0.23 | -0.33 | 0.31 | 0.35 | 0.28 | 0.27 | -0.19 | 0.74 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 0.56 | -3.88% | 5.03% | 40.0% |
| 2 | -0.62 | 0.32 | -1.71% | 2.33% | 18.5% |
| 5 | -0.33 | 0.22 | -0.95% | 1.35% | 10.7% |
| 10 | -0.29 | 0.09 | -0.90% | 0.93% | 7.4% |
| 20 | -0.32 | -0.05 | -1.08% | 0.67% | 5.3% |
| 40 | -0.38 | -0.17 | -1.38% | 0.51% | 4.1% |
| 60 | -0.42 | -0.23 | -1.57% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.22 | -0.22 | -0.29 | -0.25 | -0.24 | -0.23 | -0.25 | -0.26 | -0.25 | -0.21 | -0.22 | -0.28 | -0.31 | -0.29 | -0.29 | -0.30 | -0.31 | -0.39 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.68 | -0.45 | 2.68 | -0.45 | 1.51 | 0.99 |
| 2013 | -0.15 | 0.54 | -3.55 | 0.54 | -3.55 | -0.05 | -0.72 |
| 2014 | -0.23 | -0.14 | -3.28 | -0.14 | -3.28 | -0.16 | -0.73 |
| 2015 | -0.82 | -1.41 | -4.22 | -1.41 | -4.22 | -1.57 | -2.03 |
| 2016 | 0.00 | 0.87 | -2.11 | 0.87 | -2.11 | 1.62 | 1.07 |
| 2017 | -0.22 | -0.07 | -3.35 | -0.07 | -3.35 | -0.58 | -1.08 |
| 2018 | -0.59 | -0.33 | -3.25 | -0.33 | -3.25 | -0.81 | -1.29 |
| 2019 | 0.07 | 0.37 | -2.26 | 0.37 | -2.26 | 0.63 | 0.20 |
| 2020 | -0.18 | 1.32 | 0.33 | 1.32 | 0.33 | 0.33 | 0.13 |
| 2021 | -0.33 | 1.08 | -1.09 | 1.08 | -1.09 | -0.01 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 104% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.40% against 1.41%).
- Against the market: long side 1.09% a year (Sharpe 0.80), short side 0.32% (Sharpe 0.24; positive = its names lagged the market); long share 77%. Raw: long 8.97%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.70% | 0.69 | 0.33 |
| mid | 24% | 0.34% | 0.34 | 0.33 |
| high | 26% | 0.37% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.033% | -2.4% | 1919 |
| SEDG@2015-03-26 | SEDG | -0.031% | -2.2% | 1376 |
| GME@2004-01-02 | GME | -0.031% | -2.2% | 2147 |
| MGNX@2013-10-10 | MGNX | 0.030% | 2.1% | 1430 |
| AMC@2013-12-18 | AMC | -0.030% | -2.1% | 1433 |
| INSM@2004-01-02 | INSM | 0.028% | 2.0% | 1958 |
| SPN@2004-01-02 | SPN | 0.027% | 1.9% | 1741 |
| TWLO@2016-06-23 | TWLO | -0.026% | -1.9% | 1076 |
| AKN@2004-11-24 | AKRX | -0.024% | -1.7% | 1659 |
| EXAS@2004-01-02 | EXAS | -0.024% | -1.7% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2108% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00098 | 170.8% | 0.1678% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1467% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1362% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1293% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1289% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00128 | 95.2% | -0.1222% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00060 | 193.5% | -0.1168% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00090 | 120.1% | -0.1079% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00096 | 112.2% | 0.1078% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.24 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **73,397**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
