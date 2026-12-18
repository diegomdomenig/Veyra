# r2_pa26_sparse_basket_coint__p1_nogate

Control (one partner, every stock): __p1 without the ADF and half-life gate, the coverage of the basket.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 179% / 12% / -1% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.42 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.31 |
| residual Sharpe after momentum and reversal | 0.60 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.33 |
| rank IC x 100 | -0.32 | -0.44 |
| IC t-stat | -2.42 | -2.90 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.86 |
| Sharpe, gross, best-net half-life | 0.12 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.20 |
| best-net half-life | 5 | 5 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.60** | -0.37 | 0.24 | 0.68 |
| unsmoothed (h0) | 0.37 | 0.60 | -0.37 | 0.24 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | -0.08 | -0.07 | 0.05 | 0.14 | -0.74 | -0.19 | -0.22 | -0.34 | 0.29 | 0.34 | 0.26 | 0.24 | -0.19 | 0.73 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.37 | -1.53% | 2.14% | 17.0% |
| 2 | -0.35 | 0.21 | -0.82% | 1.07% | 8.5% |
| 5 | -0.30 | 0.12 | -0.71% | 0.75% | 6.0% |
| 10 | -0.32 | -0.00 | -0.80% | 0.55% | 4.3% |
| 20 | -0.35 | -0.09 | -0.92% | 0.44% | 3.5% |
| 40 | -0.40 | -0.18 | -1.12% | 0.38% | 3.0% |
| 60 | -0.44 | -0.23 | -1.28% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.33 | -0.35 | -0.37 | -0.38 | -0.37 | -0.38 | -0.38 | -0.39 | -0.38 | -0.38 | -0.40 | -0.41 | -0.44 | -0.42 | -0.41 | -0.43 | -0.44 | -0.43 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.54 | 0.48 | 1.54 | 0.48 | 1.29 | 0.86 |
| 2013 | -0.28 | -0.28 | -2.04 | -0.28 | -2.04 | -0.36 | -1.05 |
| 2014 | -0.19 | -0.36 | -1.96 | -0.36 | -1.96 | -0.31 | -0.95 |
| 2015 | -1.14 | -1.35 | -2.50 | -1.35 | -2.50 | -1.16 | -1.60 |
| 2016 | 0.19 | 1.92 | 0.55 | 1.92 | 0.55 | 2.10 | 1.55 |
| 2017 | -0.28 | -0.73 | -2.20 | -0.73 | -2.20 | -0.81 | -1.38 |
| 2018 | -0.48 | -0.42 | -1.79 | -0.42 | -1.79 | -1.19 | -1.70 |
| 2019 | -0.08 | 0.50 | -0.52 | 0.50 | -0.52 | 0.62 | 0.21 |
| 2020 | -0.24 | 1.37 | 0.79 | 1.37 | 0.79 | 0.71 | 0.46 |
| 2021 | -0.69 | 0.02 | -1.05 | 0.02 | -1.05 | -0.52 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 179% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.94% against 0.85%).
- Against the market: long side 0.66% a year (Sharpe 0.55), short side 0.20% (Sharpe 0.14; positive = its names lagged the market); long share 77%. Raw: long 8.54%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.46% | 0.51 | 0.33 |
| mid | 23% | 0.20% | 0.19 | 0.33 |
| high | 23% | 0.19% | 0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.036% | -4.3% | 948 |
| ICPT@2012-10-11 | ICPT | -0.034% | -4.0% | 1935 |
| OMER@2009-10-08 | OMER | 0.034% | 4.0% | 1709 |
| GME@2004-01-02 | GME | -0.032% | -3.7% | 2192 |
| INSM@2004-01-02 | INSM | 0.031% | 3.6% | 1978 |
| AXSM@2015-11-19 | AXSM | -0.030% | -3.5% | 637 |
| GLNG@2004-01-02 | GLNG | 0.030% | 3.5% | 2428 |
| BRKS@2004-01-02 | AZTA | 0.029% | 3.4% | 2484 |
| CSTM@2013-05-23 | CSTM | 0.029% | 3.4% | 1605 |
| TGTX@2013-05-30 | TGTX | -0.027% | -3.2% | 1506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2634% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00110 | 130.0% | 0.1433% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1290% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1183% | 1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1166% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1159% | 1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00141 | -81.2% | 0.1145% | 1.3% | yes |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00187 | 60.2% | -0.1124% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00099 | 112.4% | -0.1112% | -1.3% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00145 | 76.2% | 0.1106% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.34 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **60,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
