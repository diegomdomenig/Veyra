# r2_pa32_fresh_divergence__d10

PA32 with the age decay at 10 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 11% / -6% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.51 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.26% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.46 |
| residual Sharpe after momentum and reversal | 0.49 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.48 |
| rank IC x 100 | -0.21 | -0.23 |
| IC t-stat | -1.51 | -1.45 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.33 |
| Sharpe, gross, best-net half-life | 0.12 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.74 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.49** | -0.34 | 0.43 | 0.71 |
| unsmoothed (h0) | 0.52 | 0.49 | -0.34 | 0.43 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.30 | -0.09 | -0.09 | 0.07 | 0.16 | -0.72 | -0.26 | -0.23 | -0.33 | 0.31 | 0.36 | 0.28 | 0.27 | -0.19 | 0.74 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.52 | -3.12% | 4.27% | 33.9% |
| 2 | -0.42 | 0.35 | -1.19% | 1.96% | 15.5% |
| 5 | -0.25 | 0.25 | -0.74% | 1.23% | 9.8% |
| 10 | -0.24 | 0.12 | -0.75% | 0.86% | 6.9% |
| 20 | -0.29 | -0.03 | -0.99% | 0.63% | 5.0% |
| 40 | -0.36 | -0.16 | -1.34% | 0.49% | 3.9% |
| 60 | -0.40 | -0.22 | -1.54% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.24 | -0.30 | -0.27 | -0.25 | -0.25 | -0.26 | -0.25 | -0.26 | -0.21 | -0.23 | -0.27 | -0.31 | -0.28 | -0.29 | -0.31 | -0.31 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.44 | -0.06 | 2.44 | -0.06 | 1.50 | 1.03 |
| 2013 | -0.16 | 0.16 | -3.10 | 0.16 | -3.10 | -0.20 | -0.81 |
| 2014 | -0.23 | -0.27 | -2.78 | -0.27 | -2.78 | -0.09 | -0.61 |
| 2015 | -0.92 | -1.60 | -3.81 | -1.60 | -3.81 | -1.58 | -1.99 |
| 2016 | 0.07 | 1.09 | -1.29 | 1.09 | -1.29 | 1.72 | 1.22 |
| 2017 | -0.31 | -0.21 | -2.73 | -0.21 | -2.73 | -0.53 | -0.99 |
| 2018 | -0.64 | -0.26 | -2.61 | -0.26 | -2.61 | -0.84 | -1.28 |
| 2019 | 0.17 | 0.73 | -1.38 | 0.73 | -1.38 | 0.73 | 0.34 |
| 2020 | -0.18 | 1.28 | 0.46 | 1.28 | 0.46 | 0.34 | 0.15 |
| 2021 | -0.31 | 0.99 | -0.73 | 0.99 | -0.73 | 0.05 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 102% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.43% against 1.40%).
- Against the market: long side 0.98% a year (Sharpe 0.71), short side 0.43% (Sharpe 0.29; positive = its names lagged the market); long share 70%. Raw: long 8.86%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.68% | 0.66 | 0.33 |
| mid | 27% | 0.38% | 0.36 | 0.33 |
| high | 24% | 0.34% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -3.5% | 2273 |
| ICPT@2012-10-11 | ICPT | -0.036% | -2.6% | 1987 |
| MGNX@2013-10-10 | MGNX | 0.029% | 2.1% | 1485 |
| INSM@2004-01-02 | INSM | 0.029% | 2.0% | 1999 |
| AMC@2013-12-18 | AMC | -0.027% | -1.9% | 1464 |
| SEDG@2015-03-26 | SEDG | -0.026% | -1.9% | 1446 |
| OSTK@2004-01-02 | OSTK | -0.026% | -1.9% | 2171 |
| FPRX@2013-09-18 | FPRX | -0.026% | -1.8% | 1151 |
| GHQ@2008-03-20 | IRDM | 0.025% | 1.8% | 2495 |
| SPN@2004-01-02 | SPN | 0.025% | 1.8% | 1756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00087 | 281.1% | -0.2437% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00119 | 170.8% | 0.2037% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1510% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1401% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00102 | 130.4% | 0.1337% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00136 | 95.2% | -0.1297% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1285% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1283% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00077 | 145.0% | 0.1119% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00054 | 193.5% | -0.1051% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.22 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **73,201**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
