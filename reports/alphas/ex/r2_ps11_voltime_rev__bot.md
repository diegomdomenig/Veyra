# r2_ps11_voltime_rev__bot

PS11 main within the less liquid half.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 11% / 4% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.63 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 13.7% |
| cost-model cost a year | 6.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.25% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.63 |
| residual Sharpe after momentum and reversal | -0.04 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.64 |
| rank IC x 100 | -0.11 | -0.07 |
| IC t-stat | -1.14 | -0.66 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.66 |
| Sharpe, gross, best-net half-life | 0.48 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **-0.04** | 0.01 | 0.81 | 0.82 |
| unsmoothed (h0) | 0.70 | -0.04 | 0.01 | 0.81 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | 0.05 | -0.11 | 0.05 | 0.24 | -0.38 | -0.49 | -0.11 | -0.31 | 0.18 | 0.28 | 0.16 | 0.19 | -0.05 | 0.52 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | 0.70 | -5.42% | 7.48% | 59.3% |
| 2 | -0.70 | 0.61 | -2.44% | 4.31% | 34.2% |
| 5 | -0.40 | 0.56 | -1.40% | 3.09% | 24.5% |
| 10 | -0.17 | 0.57 | -0.60% | 2.32% | 18.4% |
| 20 | -0.09 | 0.48 | -0.30% | 1.72% | 13.7% |
| 40 | -0.12 | 0.30 | -0.44% | 1.29% | 10.2% |
| 60 | -0.18 | 0.19 | -0.65% | 1.10% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.18 | -0.29 | -0.25 | -0.16 | -0.15 | -0.08 | -0.07 | 0.03 | 0.12 | 0.10 | 0.03 | -0.08 | -0.06 | -0.02 | -0.05 | -0.03 | -0.06 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.75 | -1.77 | 2.75 | -1.77 | 1.79 | 0.92 |
| 2013 | -0.21 | 0.79 | -4.59 | 0.79 | -4.59 | -1.52 | -2.59 |
| 2014 | -0.19 | -0.43 | -4.08 | -0.43 | -4.08 | -0.11 | -0.80 |
| 2015 | -0.25 | 0.43 | -2.78 | 0.43 | -2.78 | -0.83 | -1.41 |
| 2016 | -0.53 | -1.58 | -4.85 | -1.58 | -4.85 | 0.98 | 0.27 |
| 2017 | -0.06 | -0.10 | -3.74 | -0.10 | -3.74 | 0.87 | 0.03 |
| 2018 | 0.18 | 1.55 | -2.10 | 1.55 | -2.10 | -0.12 | -0.90 |
| 2019 | -0.52 | -0.94 | -4.59 | -0.94 | -4.59 | 1.72 | 0.99 |
| 2020 | 0.35 | 2.25 | 1.24 | 2.25 | 1.24 | 0.76 | 0.49 |
| 2021 | -0.10 | 0.59 | -1.55 | 0.59 | -1.55 | 1.05 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 90% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.23% against 2.31%).
- Against the market: long side 1.52% a year (Sharpe 0.60), short side 0.80% (Sharpe 0.35; positive = its names lagged the market); long share 66%. Raw: long 9.40%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.03% | 0.46 | 0.67 |
| mid | 56% | 1.28% | 0.81 | 0.33 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.065% | -2.8% | 1187 |
| GCO@2004-01-02 | GCO | 0.057% | 2.5% | 2249 |
| CSTM@2013-05-23 | CSTM | 0.054% | 2.3% | 1663 |
| HOLI@2008-08-01 | HOLI | 0.052% | 2.3% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.050% | -2.2% | 901 |
| CVI@2007-10-23 | CVI | -0.050% | -2.2% | 2157 |
| HYH@2014-11-03 | AVNS | 0.049% | 2.1% | 1551 |
| CENX@2004-01-02 | CENX | 0.048% | 2.1% | 1423 |
| XHR@2015-02-04 | XHR | 0.047% | 2.0% | 1490 |
| ICPT@2012-10-11 | ICPT | -0.046% | -2.0% | 297 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00204 | 171.6% | 0.3499% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00100 | 281.1% | -0.2804% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00139 | 193.5% | 0.2682% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00167 | 145.0% | 0.2419% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00196 | 119.6% | 0.2343% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00206 | 109.7% | 0.2258% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00213 | 95.1% | -0.2021% | -0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00226 | -87.3% | -0.1972% | -0.9% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00259 | -72.0% | -0.1863% | -0.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00199 | 84.4% | 0.1675% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.08 | -1.93 |

## Trials

Trials in this window, every evaluation counted: **8,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
