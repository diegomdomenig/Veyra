# r2_fc10_cash_vs_accrual_growth__gap2

The main score where the 10-Q came 2 or more business days after the release (catalogue: stronger there), names outside at 0.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 12% / -34% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.79 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 5.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.46 |
| residual Sharpe after momentum and reversal | 0.36 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.47 |
| rank IC x 100 | 0.20 | 0.19 |
| IC t-stat | 4.79 | 4.38 |
| P&L t-stat, gross, unsmoothed | 1.35 | 1.51 |
| Sharpe, gross, best-net half-life | 0.38 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.36** | 0.06 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.42 | 0.36 | 0.06 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.06 | 0.05 | -0.02 | -0.10 | 0.17 | -0.02 | 0.04 | 0.03 | 0.02 | -0.01 | 0.01 | -0.01 | 0.03 | 0.06 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.42 | -0.76% | 1.11% | 8.8% |
| 2 | -0.52 | 0.21 | -0.72% | 0.76% | 6.0% |
| 5 | -0.47 | 0.18 | -0.62% | 0.61% | 4.8% |
| 10 | -0.41 | 0.18 | -0.53% | 0.51% | 4.1% |
| 20 | -0.27 | 0.28 | -0.34% | 0.44% | 3.5% |
| 40 | -0.12 | 0.38 | -0.15% | 0.38% | 3.0% |
| 60 | -0.10 | 0.38 | -0.12% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.14 | 0.12 | 0.12 | 0.11 | 0.10 | 0.09 | 0.08 | 0.08 | 0.09 | 0.07 | 0.06 | 0.06 | 0.07 | 0.07 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.29 | 0.46 | 1.29 | 0.46 | 1.54 | 1.14 |
| 2013 | 0.19 | -0.20 | -1.46 | -0.20 | -1.46 | -0.59 | -1.18 |
| 2014 | 0.10 | -0.10 | -1.20 | -0.10 | -1.20 | 0.12 | -0.43 |
| 2015 | 0.36 | 1.79 | 0.69 | 1.79 | 0.69 | 1.40 | 0.85 |
| 2016 | 0.33 | 2.12 | 1.08 | 2.12 | 1.08 | 1.51 | 1.00 |
| 2017 | 0.29 | 0.24 | -0.83 | 0.24 | -0.83 | -0.19 | -0.72 |
| 2018 | 0.25 | 0.82 | -0.17 | 0.82 | -0.17 | 0.84 | 0.37 |
| 2019 | 0.08 | -0.29 | -1.46 | -0.29 | -1.46 | -1.23 | -1.74 |
| 2020 | -0.02 | -1.50 | -2.14 | -1.50 | -2.14 | -1.58 | -1.99 |
| 2021 | 0.19 | 1.22 | 0.27 | 1.22 | 0.27 | 2.26 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -80% of the gross P&L (12% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.61% against 0.60%).
- Against the market: long side 0.93% a year (Sharpe 0.53), short side -0.32% (Sharpe -0.18; positive = its names lagged the market); long share 153%. Raw: long 8.79%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.20% | 0.24 | 0.28 |
| mid | 40% | 0.24% | 0.26 | 0.30 |
| high | 26% | 0.15% | 0.16 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | -0.062% | -10.3% | 1950 |
| SPLK@2012-04-19 | SPLK | -0.054% | -8.9% | 1718 |
| NBR@2004-01-02 | NBR | 0.052% | 8.7% | 1328 |
| DV@2004-01-02 | ATGE | 0.051% | 8.5% | 877 |
| SVU@2004-01-02 | SVU | -0.050% | -8.4% | 39 |
| ABFS@2004-01-02 | ARCB | 0.050% | 8.3% | 1979 |
| PLCE@2004-01-02 | PLCE | -0.050% | -8.2% | 2078 |
| BAC@2004-01-02 | BAC | -0.049% | -8.1% | 2148 |
| DKS@2004-01-02 | DKS | -0.046% | -7.6% | 1837 |
| OIS@2004-01-02 | OIS | -0.046% | -7.6% | 848 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01584 | 18.5% | 0.2937% | 4.9% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00519 | -49.1% | -0.2552% | -4.2% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00554 | -42.8% | 0.2373% | 3.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00278 | 83.0% | 0.2306% | 3.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00194 | 114.4% | 0.2220% | 3.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00224 | 91.1% | -0.2038% | -3.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00203 | 95.9% | -0.1947% | -3.2% |  |
| 2020-11-09 | JWN@2004-01-02 | JWN | -0.00734 | 25.9% | -0.1897% | -3.2% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00872 | 20.9% | 0.1827% | 3.0% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.00394 | -43.2% | 0.1702% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.18 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **47,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
