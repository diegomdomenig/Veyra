# r2_pa25_cluster_rel_rev__1530_c2

(b) with the partial day t and clusters cut to n / 2.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.38 / 1.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.53 / 1.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 3.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.76 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.89% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.17 |
| residual Sharpe after momentum and reversal | 1.38 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.24 |
| rank IC x 100 | 0.37 | 0.36 |
| IC t-stat | 3.75 | 3.43 |
| P&L t-stat, gross, unsmoothed | 3.76 | 3.26 |
| Sharpe, gross, best-net half-life | 0.99 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.10 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.38** | 0.00 | 0.49 | 0.65 |
| unsmoothed (h0) | 1.45 | 1.38 | 0.00 | 0.49 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.01 | -0.10 | 0.05 | 0.21 | -0.39 | -0.53 | -0.10 | -0.30 | 0.20 | 0.31 | 0.18 | 0.21 | -0.08 | 0.56 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 1.45 | -4.55% | 7.59% | 60.3% |
| 2 | -0.71 | 1.29 | -1.62% | 4.32% | 34.3% |
| 5 | -0.26 | 1.30 | -0.56% | 3.17% | 25.1% |
| 10 | -0.11 | 1.16 | -0.24% | 2.48% | 19.7% |
| 20 | 0.04 | 0.99 | 0.08% | 1.79% | 14.2% |
| 40 | -0.00 | 0.67 | -0.00% | 1.27% | 10.1% |
| 60 | -0.01 | 0.54 | -0.03% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.03 | 0.04 | 0.05 | 0.02 | -0.01 | -0.04 | -0.00 | 0.03 | 0.01 | 0.00 | 0.04 | 0.06 | 0.04 | 0.05 | 0.04 | 0.06 | -0.08 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.71 | -4.16 | 2.71 | -4.16 | 2.83 | 1.56 |
| 2013 | 0.78 | 3.70 | -4.38 | 3.70 | -4.38 | 0.55 | -0.97 |
| 2014 | 0.25 | 0.55 | -4.68 | 0.55 | -4.68 | -0.75 | -1.76 |
| 2015 | 0.64 | 2.24 | -3.37 | 2.24 | -3.37 | -0.64 | -1.67 |
| 2016 | 0.15 | 0.82 | -4.43 | 0.82 | -4.43 | 2.39 | 1.13 |
| 2017 | 0.57 | 3.50 | -3.71 | 3.50 | -3.71 | 0.91 | -0.50 |
| 2018 | 0.19 | 1.93 | -4.37 | 1.93 | -4.37 | 0.30 | -1.08 |
| 2019 | -0.26 | -0.70 | -6.09 | -0.70 | -6.09 | 1.17 | -0.02 |
| 2020 | 0.69 | 2.37 | 0.93 | 2.37 | 0.93 | 2.28 | 1.79 |
| 2021 | 0.23 | 1.00 | -2.16 | 1.00 | -2.16 | 0.47 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 3.27% against 3.29%).
- Against the market: long side 1.71% a year (Sharpe 1.21), short side 1.58% (Sharpe 1.28; positive = its names lagged the market); long share 52%. Raw: long 9.59%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.41% | 1.43 | 0.29 |
| mid | 34% | 1.11% | 1.07 | 0.33 |
| high | 23% | 0.77% | 0.85 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.059% | 1.8% | 897 |
| ICPT@2012-10-11 | ICPT | -0.050% | -1.5% | 1104 |
| GME@2004-01-02 | GME | -0.035% | -1.1% | 1291 |
| GCO@2004-01-02 | GCO | 0.033% | 1.0% | 2181 |
| MDR@2004-01-02 | MDR | -0.031% | -0.9% | 879 |
| OCN@2004-01-02 | OCN | -0.030% | -0.9% | 1017 |
| CWEI@2004-01-02 |  | -0.030% | -0.9% | 922 |
| CAKE@2004-01-02 | CAKE | 0.028% | 0.8% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.028% | -0.8% | 984 |
| KSS@2004-01-02 | KSS | 0.028% | 0.8% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00142 | 230.9% | 0.3280% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2773% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1542% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00135 | 109.7% | 0.1483% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00092 | 145.0% | 0.1336% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00140 | 95.2% | -0.1335% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1300% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1198% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1133% | 0.3% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00141 | 78.7% | -0.1106% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.43 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **47,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
