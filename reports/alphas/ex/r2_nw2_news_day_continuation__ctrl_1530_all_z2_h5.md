# r2_nw2_news_day_continuation__ctrl_1530_all_z2_h5

Control for __1530_z2_h5: every name with |z1530[t]| >= 2, H = 5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 15% / 8% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.47 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.55% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / -0.14% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.54 |
| residual Sharpe after momentum and reversal | 1.13 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.51 |
| rank IC x 100 | -0.02 | -0.08 |
| IC t-stat | -0.26 | -0.78 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.70 |
| Sharpe, gross, best-net half-life | -0.20 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **1.13** | -0.03 | -0.72 | 0.30 |
| unsmoothed (h0) | 0.50 | 1.13 | -0.03 | -0.72 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.36 | -0.33 | 0.02 | 0.10 | -0.07 | -0.21 | 0.47 | 0.48 | 0.09 | 0.27 | -0.22 | -0.31 | -0.26 | -0.25 | 0.05 | 0.60 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.50 | -7.24% | 9.45% | 75.0% |
| 2 | -1.15 | 0.10 | -4.43% | 4.55% | 36.1% |
| 5 | -1.08 | -0.19 | -3.60% | 2.73% | 21.6% |
| 10 | -1.01 | -0.34 | -3.05% | 1.77% | 14.0% |
| 20 | -0.89 | -0.38 | -2.51% | 1.18% | 9.3% |
| 40 | -0.69 | -0.29 | -1.90% | 0.85% | 6.8% |
| 60 | -0.56 | -0.20 | -1.55% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.12 | -0.06 | -0.08 | -0.06 | -0.07 | -0.09 | -0.13 | -0.06 | -0.07 | -0.06 | -0.07 | -0.01 | -0.02 | -0.07 | -0.18 | -0.17 | -0.16 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.46 | -1.41 | 1.46 | -1.41 | -0.80 | -1.28 |
| 2013 | 0.08 | 3.36 | -0.31 | 3.36 | -0.31 | 0.85 | 0.27 |
| 2014 | -0.01 | 1.58 | -1.08 | 1.58 | -1.08 | 1.36 | 0.94 |
| 2015 | 0.40 | 1.48 | -0.98 | 1.48 | -0.98 | 0.38 | 0.00 |
| 2016 | 0.10 | 0.04 | -2.12 | 0.04 | -2.12 | -1.54 | -2.03 |
| 2017 | -0.13 | 1.35 | -1.14 | 1.35 | -1.14 | 0.96 | 0.47 |
| 2018 | -0.70 | -2.16 | -5.07 | -2.16 | -5.07 | 0.03 | -0.45 |
| 2019 | 0.12 | 1.30 | -1.28 | 1.30 | -1.28 | -0.51 | -0.94 |
| 2020 | -0.18 | -0.76 | -1.82 | -0.76 | -1.82 | -1.00 | -1.19 |
| 2021 | -0.03 | 0.55 | -0.93 | 0.55 | -0.93 | -0.48 | -0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 78% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.29% against 2.46%).
- Against the market: long side -0.82% a year (Sharpe -0.25), short side 3.27% (Sharpe 0.99; positive = its names lagged the market); long share -33%. Raw: long 7.06%, short -4.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.50% | -0.21 | 0.33 |
| mid | 29% | 0.71% | 0.27 | 0.34 |
| high | 92% | 2.26% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.133% | -5.4% | 418 |
| RETA@2016-05-26 | RETA | 0.128% | 5.2% | 145 |
| ENPH@2012-03-30 | ENPH | -0.115% | -4.7% | 202 |
| ICPT@2012-10-11 | ICPT | 0.115% | 4.7% | 434 |
| CRON@2018-02-27 | CRON | -0.111% | -4.5% | 160 |
| OSTK@2004-01-02 | OSTK | 0.110% | 4.5% | 401 |
| WVE@2015-11-11 | WVE | 0.107% | 4.3% | 136 |
| RAD@2004-01-02 | RAD | 0.102% | 4.1% | 351 |
| VECO@2004-01-02 | VECO | -0.098% | -4.0% | 519 |
| OCN@2004-01-02 | OCN | 0.094% | 3.8% | 226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.03548 | -38.4% | -1.3620% | -5.5% |  |
| 2020-06-18 | ENPH@2012-03-30 | ENPH | -0.07837 | 17.1% | -1.3410% | -5.4% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.03098 | 33.2% | 1.0286% | 4.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.01025 | 85.8% | 0.8793% | 3.6% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.04524 | 17.8% | -0.8051% | -3.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01065 | -72.0% | 0.7669% | 3.1% |  |
| 2020-06-22 | STAA@2004-01-02 | STAA | 0.05919 | 12.6% | 0.7486% | 3.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00811 | -87.3% | 0.7079% | 2.9% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00941 | 74.1% | -0.6977% | -2.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00763 | 83.4% | -0.6362% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.03 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **24,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
