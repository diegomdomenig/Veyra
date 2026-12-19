# r2_pa37_small_vs_large_twin__ctrl_small

Control (doubt test): PA37 with the replica built from the 30 most correlated tier-S names instead of tier L.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 12% / 0% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.98 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 13.9% |
| cost-model cost a year | 6.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.52% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.79 |
| residual Sharpe after momentum and reversal | 0.22 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.84 |
| rank IC x 100 | -0.12 | -0.15 |
| IC t-stat | -0.84 | -0.96 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.82 |
| Sharpe, gross, best-net half-life | 0.52 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.22** | 0.00 | 0.68 | 0.80 |
| unsmoothed (h0) | 0.80 | 0.22 | 0.00 | 0.68 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.01 | -0.10 | 0.05 | 0.19 | -0.42 | -0.42 | -0.11 | -0.33 | 0.20 | 0.27 | 0.17 | 0.20 | -0.07 | 0.48 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | 0.80 | -5.62% | 7.64% | 60.6% |
| 2 | -0.84 | 0.70 | -2.46% | 4.24% | 33.7% |
| 5 | -0.48 | 0.67 | -1.37% | 3.05% | 24.2% |
| 10 | -0.19 | 0.68 | -0.55% | 2.30% | 18.2% |
| 20 | -0.13 | 0.52 | -0.40% | 1.75% | 13.9% |
| 40 | -0.20 | 0.29 | -0.64% | 1.34% | 10.6% |
| 60 | -0.26 | 0.15 | -0.91% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.10 | -0.15 | -0.27 | -0.27 | -0.22 | -0.13 | -0.03 | 0.06 | 0.14 | 0.17 | 0.11 | 0.06 | -0.04 | 0.00 | 0.05 | -0.10 | -0.12 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 2.96 | -1.73 | 2.96 | -1.73 | 1.47 | 0.63 |
| 2013 | -0.11 | 1.51 | -3.52 | 1.51 | -3.52 | -1.11 | -2.20 |
| 2014 | -0.31 | -0.51 | -4.24 | -0.51 | -4.24 | -0.38 | -1.11 |
| 2015 | -0.24 | 0.43 | -3.33 | 0.43 | -3.33 | -0.62 | -1.32 |
| 2016 | -0.92 | -1.90 | -5.83 | -1.90 | -5.83 | 1.37 | 0.54 |
| 2017 | 0.20 | 0.52 | -3.80 | 0.52 | -3.80 | 1.03 | 0.11 |
| 2018 | 0.06 | 1.31 | -2.59 | 1.31 | -2.59 | 0.04 | -0.82 |
| 2019 | -0.67 | -1.28 | -5.23 | -1.28 | -5.23 | 0.90 | 0.10 |
| 2020 | 0.42 | 2.31 | 1.02 | 2.31 | 1.02 | 0.68 | 0.34 |
| 2021 | -0.06 | 1.15 | -1.36 | 1.15 | -1.36 | 1.61 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.38% against 2.27%).
- Against the market: long side 1.14% a year (Sharpe 0.56), short side 1.13% (Sharpe 0.47; positive = its names lagged the market); long share 50%. Raw: long 9.02%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.12% | 0.56 | 0.66 |
| mid | 50% | 1.13% | 0.82 | 0.34 |
| high | 1% | 0.02% | 0.53 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.069% | 3.0% | 1416 |
| CWEI@2004-01-02 | CWEI | -0.069% | -3.0% | 1148 |
| HOLI@2008-08-01 | HOLI | 0.062% | 2.7% | 2374 |
| MXWL@2004-01-02 | MXWL | -0.057% | -2.5% | 873 |
| CHRS@2014-11-06 | CHRS | 0.053% | 2.3% | 1488 |
| ICPT@2012-10-11 | ICPT | -0.049% | -2.2% | 297 |
| CTRN@2005-05-18 | CTRN | -0.044% | -1.9% | 2465 |
| HYH@2014-11-03 | AVNS | 0.043% | 1.9% | 1551 |
| ITMN@2004-01-02 | ITMN | 0.043% | 1.9% | 399 |
| KRO@2004-01-02 | KRO | -0.041% | -1.8% | 1959 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00147 | 281.1% | -0.4146% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00252 | 109.7% | 0.2762% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2587% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00138 | 171.6% | 0.2375% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00248 | 95.1% | -0.2359% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2267% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 230.9% | 0.2185% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00165 | 130.4% | 0.2151% | 0.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00260 | 82.0% | 0.2130% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00259 | 81.1% | -0.2104% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.08 | nan |

## Trials

Trials in this window, every evaluation counted: **80,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
