# r2_xs11_unfiled_news_move__pre2_z1

As __pre2 with |z[k]| >= 1.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.86 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 50% / 22% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 2.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.95 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.83 | 0.76 |
| residual Sharpe after momentum and reversal | 0.82 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.87 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.55 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.75 | 2.41 |
| Sharpe, gross, best-net half-life | 0.85 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.61 |
| best-net half-life | 10 | 20 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.82** | -0.01 | 0.12 | 0.01 |
| unsmoothed (h0) | 0.83 | 0.77 | 0.01 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.05 | -0.09 | 0.06 | 0.07 | -0.09 | -0.06 | -0.06 | -0.06 | 0.07 | 0.07 | 0.05 | 0.03 | -0.01 | 0.03 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.83 | -0.18% | 5.79% | 45.9% |
| 2 | 0.28 | 0.87 | 1.65% | 3.22% | 25.6% |
| 5 | 0.37 | 0.86 | 1.83% | 2.14% | 17.0% |
| 10 | 0.43 | 0.85 | 1.71% | 1.43% | 11.4% |
| 20 | 0.34 | 0.69 | 1.12% | 0.93% | 7.4% |
| 40 | 0.22 | 0.53 | 0.65% | 0.65% | 5.1% |
| 60 | 0.18 | 0.47 | 0.49% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.09 | 0.03 | 0.02 | 0.06 | 0.06 | 0.04 | 0.05 | 0.09 | 0.06 | 0.07 | 0.04 | 0.05 | 0.04 | 0.03 | -0.04 | -0.03 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.19 | -0.54 | -0.02 | -1.07 | 0.45 | -0.09 |
| 2013 | -0.03 | -0.65 | -1.51 | -0.79 | -2.05 | -0.92 | -1.50 |
| 2014 | 0.24 | 0.96 | 0.22 | 1.43 | 0.39 | 0.71 | 0.15 |
| 2015 | 0.23 | 0.99 | 0.27 | 2.00 | 0.88 | 0.41 | -0.10 |
| 2016 | 0.23 | 1.37 | 0.84 | 0.16 | -0.57 | 2.38 | 2.06 |
| 2017 | 0.04 | -0.44 | -1.09 | -0.88 | -1.85 | 0.31 | -0.12 |
| 2018 | 0.14 | -0.52 | -1.05 | 0.11 | -0.66 | 0.50 | 0.11 |
| 2019 | 0.23 | 2.85 | 2.36 | 2.84 | 2.12 | 1.80 | 1.45 |
| 2020 | -0.13 | 1.35 | 0.91 | 1.23 | 0.58 | 1.08 | 0.74 |
| 2021 | 0.10 | 1.50 | 0.87 | 1.46 | 0.55 | 0.51 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 85% of the gross P&L (50% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 4.90% against 5.12%).
- Against the market: long side 2.10% a year (Sharpe 0.42), short side 3.00% (Sharpe 0.61; positive = its names lagged the market); long share 41%. Raw: long 9.34%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.46% | 0.45 | 0.17 |
| mid | 28% | 1.42% | 0.37 | 0.27 |
| high | 44% | 2.24% | 0.62 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.348% | 6.8% | 2504 |
| MDR@2004-01-02 | MDR | 0.339% | 6.6% | 234 |
| SNCR@2006-06-15 | SNCR | 0.321% | 6.3% | 482 |
| MNK@2013-07-01 | MNK | -0.271% | -5.3% | 1253 |
| CLVS@2011-11-16 | CLVS | -0.268% | -5.2% | 1588 |
| RIMM@2004-01-02 | BB | -0.267% | -5.2% | 2304 |
| EPZM@2013-05-31 | EPZM | 0.254% | 5.0% | 1600 |
| NVAX@2004-01-02 | NVAX | 0.250% | 4.9% | 731 |
| SRNE@2013-10-25 | SRNE | 0.222% | 4.3% | 317 |
| SGMO@2004-01-02 | SGMO | 0.210% | 4.1% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | -0.06543 | -35.3% | 2.3109% | 4.5% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.05508 | -41.8% | -2.3031% | -4.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.04189 | 51.3% | 2.1481% | 4.2% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.06510 | -33.0% | -2.1457% | -4.2% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | -0.04995 | 40.1% | -2.0037% | -3.9% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.05822 | 32.0% | 1.8629% | 3.6% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.04114 | 43.1% | 1.7719% | 3.5% |  |
| 2020-06-15 | SLP@2004-03-17 | SLP | -0.13830 | 11.9% | -1.6473% | -3.2% |  |
| 2014-06-11 | SYNA@2004-01-02 | SYNA | -0.05089 | 29.0% | -1.4734% | -2.9% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | -0.05099 | 28.7% | -1.4624% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 44% of the gross P&L (14% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 5.72% against 5.86%).
- Against the market: long side 2.35% a year (Sharpe 0.41), short side 3.45% (Sharpe 0.62; positive = its names lagged the market); long share 41%. Raw: long 9.75%, short -3.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 2.99% | 0.73 | 0.17 |
| mid | 21% | 1.24% | 0.27 | 0.27 |
| high | 28% | 1.63% | 0.37 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALDR@2014-05-08 | ALDR | 0.527% | 9.0% | 30 |
| SNCR@2006-06-15 | SNCR | 0.395% | 6.7% | 30 |
| NKTR@2004-01-02 | NKTR | 0.393% | 6.7% | 140 |
| SRNE@2013-10-25 | SRNE | 0.383% | 6.5% | 98 |
| RIMM@2004-01-02 | BB | -0.374% | -6.4% | 483 |
| SGMO@2004-01-02 | SGMO | 0.351% | 6.0% | 119 |
| ALNY@2004-05-28 | ALNY | 0.334% | 5.7% | 377 |
| AVII@2004-01-02 | SRPT | -0.329% | -5.6% | 195 |
| DB@2004-01-02 | DB | -0.289% | -4.9% | 528 |
| EPZM@2013-05-31 | EPZM | 0.286% | 4.9% | 133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.04602 | 83.9% | 3.8608% | 6.6% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.07881 | -33.0% | -2.5975% | -4.4% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.05577 | -41.8% | -2.3321% | -4.0% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | -0.05783 | 40.1% | -2.3198% | -4.0% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.07889 | -29.3% | 2.3076% | 3.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.04338 | 51.3% | 2.2245% | 3.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.03340 | -62.3% | -2.0807% | -3.6% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.07617 | 26.3% | -2.0023% | -3.4% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.04377 | -43.2% | 1.8908% | 3.2% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | -0.05305 | -35.3% | 1.8735% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.14 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **17,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
