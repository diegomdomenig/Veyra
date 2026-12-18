# r2_pa26_sparse_basket_coint__p1_1530

Control (one partner, every stock): __p1_nogate with the spread at 15:30 of t, like-for-like with __1530.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 12% / -12% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -1.94 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.04% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.40 |
| residual Sharpe after momentum and reversal | 0.67 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.40 |
| rank IC x 100 | -0.26 | -0.39 |
| IC t-stat | -1.94 | -2.49 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.10 |
| Sharpe, gross, best-net half-life | 0.31 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.17 |
| best-net half-life | 2 | 5 |
| style R² | 0.70 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.67** | -0.36 | 0.28 | 0.67 |
| unsmoothed (h0) | 0.46 | 0.67 | -0.36 | 0.28 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.30 | -0.05 | -0.10 | 0.06 | 0.16 | -0.68 | -0.33 | -0.18 | -0.35 | 0.26 | 0.33 | 0.24 | 0.23 | -0.15 | 0.70 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.46 | -1.29% | 2.14% | 17.0% |
| 2 | -0.25 | 0.31 | -0.58% | 1.06% | 8.4% |
| 5 | -0.25 | 0.17 | -0.60% | 0.75% | 6.0% |
| 10 | -0.28 | 0.04 | -0.70% | 0.55% | 4.4% |
| 20 | -0.31 | -0.05 | -0.82% | 0.44% | 3.5% |
| 40 | -0.37 | -0.15 | -1.04% | 0.38% | 3.0% |
| 60 | -0.41 | -0.20 | -1.19% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.33 | -0.35 | -0.36 | -0.39 | -0.39 | -0.37 | -0.38 | -0.38 | -0.39 | -0.39 | -0.40 | -0.41 | -0.43 | -0.44 | -0.43 | -0.43 | -0.44 | -0.44 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.72 | 0.65 | 1.72 | 0.65 | 1.52 | 0.96 |
| 2013 | -0.25 | -0.19 | -1.94 | -0.19 | -1.94 | -0.23 | -1.16 |
| 2014 | -0.03 | 0.03 | -1.59 | 0.03 | -1.59 | -0.07 | -0.93 |
| 2015 | -1.08 | -1.21 | -2.35 | -1.21 | -2.35 | -1.23 | -1.85 |
| 2016 | 0.32 | 2.14 | 0.78 | 2.14 | 0.78 | 1.97 | 1.23 |
| 2017 | -0.25 | -0.65 | -2.14 | -0.65 | -2.14 | -0.63 | -1.43 |
| 2018 | -0.49 | -0.47 | -1.86 | -0.47 | -1.86 | -0.70 | -1.42 |
| 2019 | -0.06 | 0.44 | -0.58 | 0.44 | -0.58 | 0.56 | 0.02 |
| 2020 | -0.08 | 1.55 | 1.00 | 1.55 | 1.00 | 1.06 | 0.74 |
| 2021 | -0.72 | -0.16 | -1.21 | -0.16 | -1.21 | -0.22 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 133% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.15% against 1.10%).
- Against the market: long side 0.84% a year (Sharpe 0.71), short side 0.27% (Sharpe 0.19; positive = its names lagged the market); long share 76%. Raw: long 8.72%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.63% | 0.69 | 0.32 |
| mid | 24% | 0.26% | 0.25 | 0.34 |
| high | 19% | 0.21% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.038% | -3.4% | 946 |
| OMER@2009-10-08 | OMER | 0.032% | 2.9% | 1686 |
| GME@2004-01-02 | GME | -0.032% | -2.9% | 2184 |
| ICPT@2012-10-11 | ICPT | -0.031% | -2.8% | 1925 |
| AXSM@2015-11-19 | AXSM | -0.031% | -2.8% | 634 |
| GLNG@2004-01-02 | GLNG | 0.030% | 2.8% | 2415 |
| PCYC@2004-01-02 | PCYC | -0.029% | -2.6% | 790 |
| IMMU@2004-01-02 | IMMU | -0.029% | -2.6% | 837 |
| TGTX@2013-05-30 | TGTX | -0.028% | -2.6% | 1484 |
| PBF@2012-12-13 | PBF | 0.027% | 2.5% | 1917 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00097 | 281.1% | -0.2733% | -2.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00218 | 76.2% | 0.1659% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00114 | 130.0% | 0.1477% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00160 | -81.2% | 0.1296% | 1.2% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1231% | 1.1% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00204 | 60.2% | -0.1230% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1212% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1188% | 1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00108 | 109.7% | 0.1187% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00102 | 112.4% | -0.1152% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.33 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **60,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
