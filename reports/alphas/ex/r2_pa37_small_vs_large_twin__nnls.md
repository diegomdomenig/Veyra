# r2_pa37_small_vs_large_twin__nnls

PA37 with the elastic net's names refitted by non-negative least squares (an unshrunk hedge).

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.20 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 13.9% |
| cost-model cost a year | 6.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.65% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.88 |
| residual Sharpe after momentum and reversal | 0.39 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.93 |
| rank IC x 100 | -0.13 | -0.13 |
| IC t-stat | -1.07 | -1.04 |
| P&L t-stat, gross, unsmoothed | 2.08 | 2.06 |
| Sharpe, gross, best-net half-life | 0.67 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.43 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.39** | -0.01 | 0.56 | 0.66 |
| unsmoothed (h0) | 0.86 | 0.39 | -0.01 | 0.56 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | -0.01 | -0.11 | 0.07 | 0.20 | -0.39 | -0.41 | -0.10 | -0.31 | 0.17 | 0.24 | 0.13 | 0.18 | -0.06 | 0.43 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 0.86 | -5.67% | 7.63% | 60.6% |
| 2 | -0.91 | 0.77 | -2.43% | 4.25% | 33.7% |
| 5 | -0.47 | 0.77 | -1.26% | 3.06% | 24.3% |
| 10 | -0.17 | 0.79 | -0.44% | 2.30% | 18.3% |
| 20 | -0.06 | 0.67 | -0.16% | 1.76% | 13.9% |
| 40 | -0.09 | 0.45 | -0.27% | 1.35% | 10.7% |
| 60 | -0.12 | 0.34 | -0.37% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.17 | -0.24 | -0.24 | -0.17 | -0.12 | -0.00 | 0.06 | 0.11 | 0.15 | 0.13 | 0.07 | -0.05 | -0.05 | -0.02 | -0.16 | -0.19 | -0.13 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 3.38 | -1.52 | 3.38 | -1.52 | 1.98 | 1.05 |
| 2013 | -0.25 | 1.02 | -4.22 | 1.02 | -4.22 | -0.64 | -1.81 |
| 2014 | -0.38 | -0.17 | -4.42 | -0.17 | -4.42 | 0.10 | -0.73 |
| 2015 | -0.08 | 1.11 | -3.10 | 1.11 | -3.10 | -0.45 | -1.33 |
| 2016 | -0.68 | -1.39 | -5.86 | -1.39 | -5.86 | 1.17 | 0.24 |
| 2017 | 0.21 | 0.42 | -4.26 | 0.42 | -4.26 | 0.88 | -0.20 |
| 2018 | 0.04 | 1.44 | -2.82 | 1.44 | -2.82 | 0.23 | -0.67 |
| 2019 | -0.66 | -1.39 | -5.96 | -1.39 | -5.96 | 1.36 | 0.48 |
| 2020 | 0.02 | 1.89 | 0.52 | 1.89 | 0.52 | 0.53 | 0.16 |
| 2021 | -0.10 | 1.40 | -1.55 | 1.40 | -1.55 | 1.81 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.27% against 2.21%).
- Against the market: long side 1.34% a year (Sharpe 0.62), short side 0.88% (Sharpe 0.43; positive = its names lagged the market); long share 60%. Raw: long 9.22%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.04% | 0.55 | 0.66 |
| mid | 52% | 1.16% | 0.92 | 0.34 |
| high | 1% | 0.02% | 0.41 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.065% | -2.9% | 1158 |
| HOLI@2008-08-01 | HOLI | 0.057% | 2.6% | 2385 |
| MXWL@2004-01-02 | MXWL | -0.057% | -2.6% | 861 |
| GCO@2004-01-02 | GCO | 0.056% | 2.5% | 2210 |
| CHRS@2014-11-06 | CHRS | 0.054% | 2.5% | 1488 |
| SSRI@2004-01-02 | SSRM | -0.052% | -2.3% | 2056 |
| MGNX@2013-10-10 | MGNX | 0.050% | 2.3% | 1418 |
| ICPT@2012-10-11 | ICPT | -0.049% | -2.2% | 282 |
| KOP@2006-02-01 | KOP | 0.049% | 2.2% | 2436 |
| VECO@2004-01-02 | VECO | 0.047% | 2.1% | 2127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00158 | 281.1% | -0.4438% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00180 | 193.5% | 0.3490% | 1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00270 | 109.7% | 0.2960% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00273 | 95.1% | -0.2590% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00140 | 171.6% | 0.2399% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00138 | 170.8% | 0.2360% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2332% | 1.1% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00353 | 66.0% | 0.2331% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 130.4% | 0.2076% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00168 | 121.7% | 0.2044% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.08 | nan |

## Trials

Trials in this window, every evaluation counted: **80,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
