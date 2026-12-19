# r2_pa37_small_vs_large_twin__sic

PA37 with the tier-L candidates taken from the stock's own sic2 only.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 12% / -2% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.85 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 13.9% |
| cost-model cost a year | 6.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.23% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.84 |
| residual Sharpe after momentum and reversal | 0.37 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.89 |
| rank IC x 100 | -0.13 | -0.16 |
| IC t-stat | -0.99 | -1.12 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.91 |
| Sharpe, gross, best-net half-life | 0.57 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.45 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.37** | -0.01 | 0.69 | 0.77 |
| unsmoothed (h0) | 0.86 | 0.37 | -0.01 | 0.69 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | -0.02 | -0.09 | 0.05 | 0.19 | -0.40 | -0.42 | -0.11 | -0.31 | 0.18 | 0.25 | 0.15 | 0.18 | -0.06 | 0.45 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 0.86 | -5.42% | 7.68% | 60.9% |
| 2 | -0.79 | 0.76 | -2.29% | 4.25% | 33.7% |
| 5 | -0.42 | 0.72 | -1.21% | 3.05% | 24.2% |
| 10 | -0.12 | 0.74 | -0.36% | 2.30% | 18.3% |
| 20 | -0.08 | 0.57 | -0.26% | 1.75% | 13.9% |
| 40 | -0.10 | 0.39 | -0.32% | 1.34% | 10.7% |
| 60 | -0.13 | 0.28 | -0.44% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.10 | -0.14 | -0.24 | -0.27 | -0.22 | -0.16 | -0.04 | 0.03 | 0.12 | 0.19 | 0.14 | 0.07 | -0.00 | 0.01 | 0.03 | -0.11 | -0.13 | -0.10 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 3.19 | -1.72 | 3.19 | -1.72 | 1.95 | 1.02 |
| 2013 | -0.20 | 1.59 | -3.61 | 1.59 | -3.61 | -1.03 | -2.08 |
| 2014 | -0.33 | -0.72 | -4.46 | -0.72 | -4.46 | 0.03 | -0.72 |
| 2015 | -0.26 | 0.86 | -2.68 | 0.86 | -2.68 | -0.74 | -1.48 |
| 2016 | -0.77 | -1.38 | -5.23 | -1.38 | -5.23 | 1.47 | 0.62 |
| 2017 | 0.20 | 0.54 | -3.58 | 0.54 | -3.58 | 1.02 | 0.10 |
| 2018 | 0.04 | 1.34 | -2.30 | 1.34 | -2.30 | -0.05 | -0.85 |
| 2019 | -0.65 | -1.10 | -4.94 | -1.10 | -4.94 | 1.06 | 0.29 |
| 2020 | 0.36 | 2.36 | 1.12 | 2.36 | 1.12 | 0.70 | 0.37 |
| 2021 | -0.24 | 0.82 | -1.70 | 0.82 | -1.70 | 1.35 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 89% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.59% against 2.51%).
- Against the market: long side 1.69% a year (Sharpe 0.74), short side 0.82% (Sharpe 0.34; positive = its names lagged the market); long share 67%. Raw: long 9.57%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.02% | 0.50 | 0.66 |
| mid | 58% | 1.45% | 0.98 | 0.34 |
| high | 1% | 0.03% | 0.81 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.080% | -3.2% | 1133 |
| MXWL@2004-01-02 | MXWL | -0.065% | -2.6% | 879 |
| ICPT@2012-10-11 | ICPT | -0.064% | -2.6% | 297 |
| MGNX@2013-10-10 | MGNX | 0.061% | 2.4% | 1438 |
| BZH@2004-01-02 | BZH | 0.054% | 2.1% | 2097 |
| CHRS@2014-11-06 | CHRS | 0.052% | 2.1% | 1488 |
| GIII@2004-01-02 | GIII | 0.051% | 2.0% | 2300 |
| CTRN@2005-05-18 | CTRN | -0.050% | -2.0% | 2453 |
| INSP@2004-01-02 | BCOR | -0.050% | -2.0% | 2473 |
| HYH@2014-11-03 | AVNS | 0.047% | 1.9% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00183 | 281.1% | -0.5151% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00136 | 230.9% | 0.3147% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00148 | 193.5% | 0.2868% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00283 | 95.1% | -0.2687% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2578% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00150 | 170.8% | 0.2557% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00146 | 171.6% | 0.2500% | 1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00281 | -87.3% | -0.2456% | -1.0% | yes |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00345 | 66.0% | 0.2274% | 0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00213 | 95.9% | 0.2039% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.03 | nan |

## Trials

Trials in this window, every evaluation counted: **80,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
