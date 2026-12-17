# r2_pr17_predicted_jump_premium__annual_any

As __annual on price-volume or volume-only events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 153% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.72 |
| residual Sharpe after momentum and reversal | 0.90 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.63 |
| rank IC x 100 | 0.31 | 0.09 |
| IC t-stat | 3.22 | 1.01 |
| P&L t-stat, gross, unsmoothed | 2.72 | 2.06 |
| Sharpe, gross, best-net half-life | 0.24 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.90** | 0.09 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.94 | 0.90 | 0.09 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | 0.38 | -0.07 | 0.00 | 0.22 | 0.54 | -0.01 | 0.51 | -0.05 | -0.32 | -0.43 | -0.45 | -0.22 | 0.41 | 0.64 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 0.94 | -1.75% | 2.76% | 21.9% |
| 2 | -0.94 | 0.74 | -1.34% | 2.15% | 17.1% |
| 5 | -0.85 | 0.46 | -1.30% | 1.75% | 13.9% |
| 10 | -0.78 | 0.24 | -1.29% | 1.43% | 11.3% |
| 20 | -0.57 | 0.15 | -1.08% | 1.12% | 8.9% |
| 40 | -0.29 | 0.20 | -0.65% | 0.85% | 6.7% |
| 60 | -0.16 | 0.24 | -0.39% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.27 | 0.19 | 0.19 | 0.17 | 0.10 | 0.05 | -0.04 | -0.07 | -0.09 | -0.08 | -0.10 | -0.12 | -0.16 | -0.06 | -0.02 | -0.03 | -0.01 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 1.86 | -1.25 | 1.86 | -1.25 | -0.29 | -0.86 |
| 2013 | 0.40 | -0.29 | -3.37 | -0.29 | -3.37 | -1.47 | -2.27 |
| 2014 | 0.78 | 2.86 | -0.06 | 2.86 | -0.06 | -0.97 | -1.68 |
| 2015 | 0.67 | 2.03 | -0.47 | 2.03 | -0.47 | 1.22 | 0.75 |
| 2016 | 0.09 | 0.28 | -2.05 | 0.28 | -2.05 | -1.66 | -2.06 |
| 2017 | 0.04 | -0.10 | -2.92 | -0.10 | -2.92 | 0.94 | 0.36 |
| 2018 | -0.14 | -0.44 | -3.06 | -0.44 | -3.06 | 0.50 | 0.03 |
| 2019 | 0.11 | 0.39 | -2.00 | 0.39 | -2.00 | -0.33 | -0.73 |
| 2020 | 0.31 | 2.61 | 1.19 | 2.61 | 1.19 | 2.20 | 1.96 |
| 2021 | 0.29 | -0.16 | -1.91 | -0.16 | -1.91 | -0.14 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 153% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.14% against 1.25%).
- Against the market: long side 1.21% a year (Sharpe 1.07), short side 0.05% (Sharpe 0.07; positive = its names lagged the market); long share 96%. Raw: long 9.04%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.13% | 0.15 | 0.34 |
| mid | 34% | 0.43% | 0.54 | 0.34 |
| high | 55% | 0.69% | 0.92 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.046% | 3.7% | 2181 |
| SGMS@2004-01-02 | SGMS | -0.035% | -2.8% | 2517 |
| GIII@2004-01-02 | GIII | 0.034% | 2.7% | 2517 |
| TDSC@2004-01-02 | DDD | -0.034% | -2.7% | 2420 |
| STRP@2013-08-01 |  | 0.033% | 2.6% | 382 |
| SYNA@2004-01-02 | SYNA | 0.030% | 2.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.030% | 2.4% | 2460 |
| ICPT@2004-01-02 | ICPT | -0.030% | -2.4% | 1831 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 2.3% | 2331 |
| NAV@2004-01-02 |  | 0.028% | 2.2% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00174 | 151.2% | 0.2633% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00145 | 146.0% | 0.2114% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00123 | 168.1% | 0.2072% | 1.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00089 | 229.0% | 0.2041% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00119 | 171.6% | 0.2035% | 1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00193 | -89.9% | -0.1738% | -1.4% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1683% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00132 | 114.4% | 0.1512% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00082 | 170.8% | -0.1407% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00102 | 130.0% | 0.1329% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.20 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **3,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
