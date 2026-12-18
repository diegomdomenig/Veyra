# r2_pa25_cluster_rel_rev__sum5_c2

(b) with clusters cut to about n / 2 (mostly pairs and triples).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.95 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.22 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 14.1% |
| cost-model cost a year | 4.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.75% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.90 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.90 |
| residual Sharpe after momentum and reversal | 0.95 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.95 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 0.73 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.60 | 2.21 |
| Sharpe, gross, best-net half-life | 0.88 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.13 | **0.95** | -0.08 | 0.39 | 0.57 |
| unsmoothed (h0) | 1.08 | 0.82 | -0.01 | 0.47 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.35 | -0.02 | -0.10 | 0.04 | 0.21 | -0.42 | -0.45 | -0.11 | -0.30 | 0.21 | 0.31 | 0.19 | 0.22 | -0.09 | 0.52 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.76 | 1.08 | -5.60% | 7.53% | 59.7% |
| 2 | -1.12 | 1.10 | -2.29% | 4.29% | 34.1% |
| 5 | -0.56 | 1.13 | -1.12% | 3.15% | 25.0% |
| 10 | -0.33 | 1.02 | -0.66% | 2.46% | 19.6% |
| 20 | -0.10 | 0.88 | -0.22% | 1.78% | 14.1% |
| 40 | -0.14 | 0.54 | -0.30% | 1.26% | 10.0% |
| 60 | -0.15 | 0.40 | -0.36% | 1.04% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.06 | 0.01 | 0.00 | -0.03 | -0.00 | 0.04 | 0.02 | 0.00 | 0.04 | 0.03 | 0.05 | 0.05 | 0.03 | 0.05 | -0.05 | -0.13 | -0.14 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.87 | 0.09 | 3.41 | -4.06 | 2.67 | 1.38 |
| 2013 | 0.40 | 1.21 | -2.07 | 3.31 | -5.53 | -0.10 | -1.63 |
| 2014 | -0.31 | -0.40 | -2.52 | -1.04 | -6.66 | -0.83 | -1.87 |
| 2015 | 0.05 | 0.18 | -1.97 | 1.06 | -4.80 | -1.05 | -2.09 |
| 2016 | -0.17 | 1.75 | -0.62 | -0.42 | -6.38 | 2.65 | 1.38 |
| 2017 | 0.32 | 1.36 | -1.42 | 2.52 | -4.64 | 0.74 | -0.67 |
| 2018 | 0.08 | 0.83 | -1.82 | 1.33 | -5.12 | 0.26 | -1.12 |
| 2019 | -0.48 | 0.90 | -1.34 | -0.66 | -6.46 | 1.49 | 0.29 |
| 2020 | 0.33 | 2.04 | 1.27 | 2.15 | 0.54 | 2.03 | 1.52 |
| 2021 | 0.05 | 1.19 | -0.40 | 0.84 | -2.90 | 0.46 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.13

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.36% against 2.28%).
- Against the market: long side 1.32% a year (Sharpe 1.04), short side 0.96% (Sharpe 0.87; positive = its names lagged the market); long share 58%. Raw: long 9.19%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.43% | 0.45 | 0.31 |
| mid | 39% | 0.90% | 0.95 | 0.33 |
| high | 42% | 0.96% | 1.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.083% | -3.6% | 1277 |
| WLT@2004-01-02 | WLT | -0.035% | -1.5% | 583 |
| CRZO@2004-01-02 |  | 0.035% | 1.5% | 1947 |
| TRGP@2010-12-07 | TRGP | -0.032% | -1.4% | 2305 |
| INSP@2004-01-02 | BCOR | -0.032% | -1.4% | 1679 |
| ABX@2004-01-02 | GOLD | -0.030% | -1.3% | 2336 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.3% | 1057 |
| TGI@2004-01-02 | TGI | 0.029% | 1.3% | 2430 |
| ITCI@2014-01-31 | ITCI | -0.028% | -1.2% | 729 |
| W@2014-10-02 | W | -0.028% | -1.2% | 740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00196 | 281.1% | -0.5497% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00146 | 193.5% | -0.2831% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1909% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 130.4% | 0.1659% | 0.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00218 | 74.6% | 0.1628% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00142 | 109.7% | 0.1557% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1443% | -0.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00165 | -82.8% | 0.1367% | 0.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1360% | 0.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00192 | 70.5% | -0.1351% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.18% against 2.18%).
- Against the market: long side 1.16% a year (Sharpe 0.90), short side 1.03% (Sharpe 0.90; positive = its names lagged the market); long share 53%. Raw: long 9.04%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.66% | 0.72 | 0.30 |
| mid | 33% | 0.72% | 0.77 | 0.33 |
| high | 36% | 0.80% | 0.92 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.053% | -2.4% | 1127 |
| MGNX@2013-10-10 | MGNX | 0.049% | 2.3% | 897 |
| GME@2004-01-02 | GME | -0.036% | -1.6% | 1291 |
| CRZO@2004-01-02 |  | 0.035% | 1.6% | 1883 |
| PAAS@2004-01-02 | PAAS | 0.034% | 1.6% | 2349 |
| GIII@2004-01-02 | GIII | 0.033% | 1.5% | 2034 |
| GCO@2004-01-02 | GCO | 0.033% | 1.5% | 2181 |
| CWEI@2004-01-02 |  | -0.031% | -1.4% | 947 |
| VECO@2004-01-02 | VECO | 0.029% | 1.3% | 1425 |
| SCSS@2004-01-02 | SNBR | 0.029% | 1.3% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00112 | 281.1% | -0.3148% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 230.9% | 0.3122% | 1.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00144 | 109.7% | 0.1580% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1529% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1456% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00108 | 130.0% | 0.1408% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1166% | 0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00143 | 78.7% | -0.1124% | -0.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00108 | 98.0% | 0.1055% | 0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00125 | 84.4% | 0.1054% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.12 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **46,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
