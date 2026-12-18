# r2_pm2_resid_mom_pca__common_xraw

PCA factor part 12-1 with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.38 |
| residual Sharpe after momentum and reversal | 0.38 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.43 |
| rank IC x 100 | 0.08 | 0.35 |
| IC t-stat | 0.78 | 2.31 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.22 |
| Sharpe, gross, best-net half-life | 0.40 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.16 |
| best-net half-life | 10 | 5 |
| style R² | 0.08 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.38** | 0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.38 | 0.05 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.20 | 0.09 | -0.00 | -0.09 | 0.02 | 0.06 | 0.07 | 0.08 | -0.08 | -0.05 | -0.01 | 0.06 | -0.03 | 0.08 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.42 | -0.31% | 1.17% | 9.3% |
| 2 | 0.10 | 0.41 | 0.26% | 0.57% | 4.6% |
| 5 | 0.16 | 0.42 | 0.41% | 0.43% | 3.4% |
| 10 | 0.17 | 0.40 | 0.43% | 0.37% | 2.9% |
| 20 | 0.14 | 0.37 | 0.36% | 0.33% | 2.6% |
| 40 | 0.12 | 0.35 | 0.30% | 0.31% | 2.5% |
| 60 | 0.11 | 0.34 | 0.28% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.11 | 0.11 | 0.12 | 0.13 | 0.13 | 0.14 | 0.13 | 0.12 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.30 | -0.38 | 0.30 | -0.38 | 0.49 | 0.20 |
| 2013 | 0.26 | 0.59 | -0.15 | 0.59 | -0.15 | 0.76 | 0.43 |
| 2014 | 0.08 | 0.66 | -0.11 | 0.66 | -0.11 | 0.49 | 0.15 |
| 2015 | 0.42 | 2.06 | 1.42 | 2.06 | 1.42 | 2.28 | 1.99 |
| 2016 | 0.36 | 1.41 | 0.87 | 1.41 | 0.87 | 1.29 | 1.04 |
| 2017 | -0.44 | -0.68 | -1.36 | -0.68 | -1.36 | -0.80 | -1.08 |
| 2018 | -0.44 | -0.96 | -1.93 | -0.96 | -1.93 | -0.74 | -1.12 |
| 2019 | 0.66 | 1.29 | 0.52 | 1.29 | 0.52 | 1.08 | 0.74 |
| 2020 | 0.28 | 1.36 | 1.06 | 1.36 | 1.06 | 1.12 | 0.95 |
| 2021 | -0.59 | -1.08 | -1.42 | -1.08 | -1.42 | -0.96 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 120% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.15% against 1.11%).
- Against the market: long side 0.29% a year (Sharpe 0.19), short side 0.79% (Sharpe 0.47; positive = its names lagged the market); long share 27%. Raw: long 8.17%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.60% | 0.49 | 0.34 |
| mid | 6% | 0.06% | 0.05 | 0.33 |
| high | 41% | 0.46% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.043% | 3.9% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.043% | 3.9% | 442 |
| OMI@2004-01-02 | OMI | -0.043% | -3.8% | 2367 |
| PBYI@2012-10-19 | PBYI | -0.041% | -3.7% | 1839 |
| AVII@2004-01-02 | SRPT | -0.040% | -3.6% | 2328 |
| OSTK@2004-01-02 | OSTK | 0.039% | 3.5% | 2181 |
| GMCR@2004-01-02 |  | -0.038% | -3.4% | 1068 |
| ANGI@2011-11-17 | ANGI | 0.038% | 3.4% | 1901 |
| RUBI@2014-04-02 | MGNI | 0.036% | 3.2% | 873 |
| PTCT@2013-06-20 | PTCT | -0.036% | -3.2% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00144 | 171.6% | 0.2470% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00142 | 168.1% | 0.2392% | 2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2331% | -2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00158 | 140.1% | -0.2209% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 230.9% | 0.2136% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00137 | 145.0% | -0.1988% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00146 | 130.0% | 0.1896% | 1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00157 | 103.9% | -0.1631% | -1.5% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00317 | 50.7% | -0.1609% | -1.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00165 | 92.5% | 0.1528% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.05 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **9,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
