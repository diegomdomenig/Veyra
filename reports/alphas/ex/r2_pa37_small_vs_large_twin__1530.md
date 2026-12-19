# r2_pa37_small_vs_large_twin__1530

PA37 with the sum ending at 15:30 of t: the last 4 full sessions plus the partial day (same replica and sd).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.33** |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -2.32 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 18.4% |
| cost-model cost a year | 9.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.11% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.33 | 1.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.33 | 1.24 |
| residual Sharpe after momentum and reversal | 1.17 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.29 |
| rank IC x 100 | 0.39 | 0.36 |
| IC t-stat | 2.47 | 2.17 |
| P&L t-stat, gross, unsmoothed | 3.16 | 3.10 |
| Sharpe, gross, best-net half-life | 0.84 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.49 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.33 | **1.17** | 0.01 | 0.65 | 0.64 |
| unsmoothed (h0) | 1.33 | 1.17 | 0.01 | 0.65 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.34 | 0.04 | -0.10 | 0.07 | 0.22 | -0.21 | -0.60 | -0.02 | -0.29 | 0.12 | 0.22 | 0.10 | 0.15 | -0.01 | 0.49 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 1.33 | -3.99% | 7.81% | 61.9% |
| 2 | -0.42 | 1.03 | -1.31% | 4.28% | 34.0% |
| 5 | -0.17 | 0.94 | -0.50% | 3.07% | 24.4% |
| 10 | -0.02 | 0.84 | -0.05% | 2.32% | 18.4% |
| 20 | -0.04 | 0.61 | -0.13% | 1.76% | 14.0% |
| 40 | -0.15 | 0.34 | -0.50% | 1.35% | 10.7% |
| 60 | -0.21 | 0.21 | -0.70% | 1.18% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.12 | -0.12 | -0.18 | -0.25 | -0.27 | -0.22 | -0.11 | -0.05 | 0.08 | 0.15 | 0.18 | 0.13 | 0.03 | -0.05 | -0.02 | 0.01 | -0.13 | -0.13 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.59 | -1.62 | 2.59 | -1.62 | 1.67 | 0.42 |
| 2013 | 0.39 | 2.18 | -2.74 | 2.18 | -2.74 | -0.32 | -1.83 |
| 2014 | 0.22 | 0.76 | -2.87 | 0.76 | -2.87 | -0.05 | -1.03 |
| 2015 | 0.30 | 0.97 | -2.59 | 0.97 | -2.59 | 0.26 | -0.75 |
| 2016 | 0.38 | 1.80 | -1.90 | 1.80 | -1.90 | 1.24 | 0.19 |
| 2017 | 0.61 | 0.18 | -3.96 | 0.18 | -3.96 | 1.05 | -0.15 |
| 2018 | 0.42 | 2.05 | -1.83 | 2.05 | -1.83 | 0.83 | -0.32 |
| 2019 | -0.34 | -0.55 | -4.30 | -0.55 | -4.30 | 0.86 | -0.27 |
| 2020 | 1.36 | 2.72 | 1.47 | 2.72 | 1.47 | 1.16 | 0.73 |
| 2021 | -0.04 | 0.72 | -1.48 | 0.72 | -1.48 | 1.65 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.33

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 4.13% against 4.07%).
- Against the market: long side 1.97% a year (Sharpe 0.94), short side 2.10% (Sharpe 0.86; positive = its names lagged the market); long share 48%. Raw: long 9.86%, short -5.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.77% | 1.29 | 0.66 |
| mid | 32% | 1.31% | 0.91 | 0.34 |
| high | -0% | -0.00% | -0.06 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.068% | 1.7% | 2461 |
| CWEI@2004-01-02 | CWEI | -0.068% | -1.7% | 1145 |
| KRYS@2017-09-20 | KRYS | 0.055% | 1.3% | 584 |
| HOLI@2008-08-01 | HOLI | 0.054% | 1.3% | 2371 |
| GCO@2004-01-02 | GCO | 0.053% | 1.3% | 2202 |
| ICPT@2012-10-11 | ICPT | -0.050% | -1.2% | 295 |
| AMBC@2013-05-01 | AMBC | -0.050% | -1.2% | 1846 |
| SGMS@2004-01-02 | SGMS | -0.047% | -1.2% | 1724 |
| SUPN@2012-05-01 | SUPN | 0.045% | 1.1% | 1469 |
| SSRI@2004-01-02 | SSRM | -0.042% | -1.0% | 2042 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00134 | 281.1% | -0.3757% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00271 | 121.7% | 0.3297% | 0.8% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.00551 | 57.4% | 0.3162% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00255 | 109.7% | 0.2795% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00274 | 96.0% | -0.2631% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00200 | 130.4% | 0.2611% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00131 | 193.5% | 0.2541% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 230.9% | -0.2408% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00166 | 145.0% | 0.2404% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00177 | 130.0% | -0.2306% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.29 | nan |

## Trials

Trials in this window, every evaluation counted: **82,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
