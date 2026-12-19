# r2_ps33_clv_resid__1530_raw

Raw CLV kernel (k = 3) on the 15:30 panel.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.06 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 22.4% |
| cost-model cost a year | 7.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / 1.14% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.04 | 0.63 |
| residual Sharpe after momentum and reversal | 1.06 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.80 |
| rank IC x 100 | 0.18 | 0.06 |
| IC t-stat | 1.29 | 0.41 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.01 |
| Sharpe, gross, best-net half-life | 1.03 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.06 |
| best-net half-life | 10 | 20 |
| style R² | 0.67 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **1.06** | -0.05 | 0.67 | 0.67 |
| unsmoothed (h0) | 1.04 | 0.72 | -0.01 | 0.46 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.32 | 0.09 | -0.12 | 0.06 | 0.29 | -0.27 | -0.70 | -0.08 | -0.26 | 0.14 | 0.25 | 0.15 | 0.17 | -0.03 | 0.67 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.05 | 1.04 | -8.57% | 11.25% | 89.3% |
| 2 | -0.79 | 1.22 | -2.43% | 5.92% | 47.0% |
| 5 | -0.22 | 1.16 | -0.66% | 3.95% | 31.3% |
| 10 | 0.01 | 1.03 | 0.02% | 2.83% | 22.4% |
| 20 | -0.01 | 0.73 | -0.02% | 2.02% | 16.0% |
| 40 | -0.09 | 0.43 | -0.31% | 1.46% | 11.6% |
| 60 | -0.16 | 0.27 | -0.55% | 1.23% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.05 | -0.08 | -0.13 | -0.21 | -0.14 | -0.02 | -0.13 | -0.23 | -0.19 | -0.04 | 0.06 | -0.04 | -0.07 | -0.03 | -0.03 | -0.05 | -0.08 | -0.13 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 2.18 | -1.83 | 1.44 | -7.06 | 2.16 | 0.47 |
| 2013 | -0.44 | 1.98 | -2.91 | 0.52 | -8.54 | 1.62 | -0.51 |
| 2014 | 0.02 | 0.35 | -2.90 | 0.29 | -6.46 | 0.12 | -1.33 |
| 2015 | 0.72 | 2.38 | -0.55 | 2.67 | -3.33 | 0.69 | -0.51 |
| 2016 | 0.52 | 1.35 | -1.69 | 2.48 | -3.10 | 0.91 | -0.55 |
| 2017 | 0.39 | 0.55 | -3.37 | 1.15 | -6.63 | 0.46 | -1.24 |
| 2018 | 0.09 | 0.91 | -2.72 | 1.07 | -5.98 | -0.21 | -1.72 |
| 2019 | 0.29 | 0.83 | -2.19 | 0.26 | -5.50 | 2.01 | 0.52 |
| 2020 | 0.60 | 2.04 | 1.17 | 1.71 | -0.09 | 1.59 | 1.12 |
| 2021 | -0.25 | 1.07 | -0.56 | 0.26 | -2.91 | 1.56 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.72% against 3.74%).
- Against the market: long side 1.98% a year (Sharpe 1.22), short side 1.75% (Sharpe 1.11; positive = its names lagged the market); long share 53%. Raw: long 9.86%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.32% | 1.03 | 0.33 |
| mid | 33% | 1.23% | 0.99 | 0.34 |
| high | 32% | 1.18% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.042% | -1.1% | 2328 |
| STRP@2013-08-01 |  | -0.039% | -1.1% | 565 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2055 |
| MBI@2004-01-02 | MBI | -0.030% | -0.8% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 0.8% | 1087 |
| CZR@2012-02-08 |  | -0.027% | -0.7% | 1822 |
| ECOM@2013-05-23 | ECOM | 0.026% | 0.7% | 641 |
| IGT@2004-01-02 | IGT | 0.025% | 0.7% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.024% | 0.6% | 2517 |
| NPO@2004-01-02 | NPO | 0.024% | 0.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00143 | 151.2% | -0.2166% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00118 | 171.6% | 0.2017% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00137 | 119.6% | 0.1634% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00146 | 109.7% | 0.1602% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1371% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1330% | -0.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00144 | 87.7% | -0.1264% | -0.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00073 | 146.0% | 0.1071% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1019% | -0.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00083 | 120.1% | -0.1002% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.92% against 2.93%).
- Against the market: long side 1.58% a year (Sharpe 1.07), short side 1.36% (Sharpe 0.92; positive = its names lagged the market); long share 54%. Raw: long 9.46%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.56% | 1.31 | 0.33 |
| mid | 27% | 0.79% | 0.65 | 0.34 |
| high | 20% | 0.59% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.043% | -1.5% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.038% | -1.3% | 2185 |
| STRP@2013-08-01 |  | -0.036% | -1.2% | 564 |
| IGT@2004-01-02 | IGT | 0.031% | 1.0% | 2517 |
| RAD@2004-01-02 | RAD | -0.030% | -1.0% | 1488 |
| WRLD@2004-01-02 | WRLD | -0.029% | -1.0% | 2480 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 0.9% | 1087 |
| WTW@2004-01-02 | WW | -0.026% | -0.9% | 2411 |
| GES@2004-01-02 | GES | 0.026% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 0.9% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00092 | 170.8% | -0.1565% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1555% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1362% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1289% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1253% | 0.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00140 | 87.7% | -0.1224% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1154% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1124% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00101 | 108.0% | 0.1095% | 0.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00121 | 87.3% | 0.1055% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.06 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **80,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
