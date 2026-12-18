# r2_xs11_unfiled_news_move__pre2_h20

As __pre2 (no 8-K from k-2 through k+4), held 20 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 44% / -5% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 3.00% |
| daily turnover | 16.6% |
| cost-model cost a year | 9.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.73% / 3.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.81 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.81 |
| residual Sharpe after momentum and reversal | 0.82 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.75 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 2.69 | 3.02 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.50 |
| Sharpe, gross, best-net half-life | 0.84 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.82** | -0.11 | 0.13 | 0.01 |
| unsmoothed (h0) | 0.84 | 0.80 | -0.09 | 0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.03 | -0.06 | 0.04 | 0.05 | -0.07 | -0.06 | -0.03 | -0.03 | 0.05 | 0.08 | 0.04 | 0.03 | 0.02 | 0.02 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.84 | 2.35% | 3.42% | 27.2% |
| 2 | 0.47 | 0.84 | 3.00% | 2.09% | 16.6% |
| 5 | 0.34 | 0.66 | 1.88% | 1.54% | 12.2% |
| 10 | 0.18 | 0.49 | 0.84% | 1.14% | 9.0% |
| 20 | 0.05 | 0.33 | 0.20% | 0.81% | 6.4% |
| 40 | 0.03 | 0.29 | 0.09% | 0.59% | 4.7% |
| 60 | 0.03 | 0.28 | 0.09% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.10 | 0.10 | 0.12 | 0.09 | 0.09 | 0.04 | 0.04 | 0.03 | 0.04 | 0.05 | 0.03 | 0.08 | 0.09 | 0.05 | -0.00 | -0.01 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.37 | -0.11 | 0.71 | 0.02 | 0.37 | -0.11 |
| 2013 | -0.13 | -1.27 | -1.83 | -1.46 | -2.28 | -1.27 | -1.83 |
| 2014 | 0.35 | 0.81 | 0.33 | 1.25 | 0.60 | 0.81 | 0.33 |
| 2015 | 0.19 | 0.62 | 0.17 | 0.71 | 0.07 | 0.62 | 0.17 |
| 2016 | 0.34 | 1.59 | 1.29 | 0.62 | 0.20 | 1.59 | 1.29 |
| 2017 | -0.13 | 0.48 | 0.07 | 0.11 | -0.49 | 0.48 | 0.07 |
| 2018 | 0.18 | 1.14 | 0.79 | 1.22 | 0.73 | 1.14 | 0.79 |
| 2019 | 0.18 | 2.36 | 2.02 | 2.75 | 2.29 | 2.36 | 2.02 |
| 2020 | 0.04 | 0.57 | 0.30 | 0.47 | 0.12 | 0.57 | 0.30 |
| 2021 | 0.13 | 0.76 | 0.39 | 1.07 | 0.56 | 0.76 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 95% of the gross P&L (44% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 4.68% against 5.34%).
- Against the market: long side 1.73% a year (Sharpe 0.32), short side 3.60% (Sharpe 0.73; positive = its names lagged the market); long share 32%. Raw: long 8.86%, short -3.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.65% | 0.21 | 0.17 |
| mid | 16% | 0.86% | 0.20 | 0.29 |
| high | 72% | 3.82% | 0.94 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTLA@2013-05-22 | PTLA | -0.586% | -11.0% | 1189 |
| MNK@2013-07-01 | MNK | -0.544% | -10.2% | 1253 |
| PTCT@2013-06-20 | PTCT | 0.502% | 9.4% | 1197 |
| MDR@2004-01-02 | MDR | 0.339% | 6.3% | 347 |
| EPZM@2013-05-31 | EPZM | 0.331% | 6.2% | 1063 |
| RIMM@2004-01-02 | BB | -0.306% | -5.7% | 2304 |
| FTCH@2018-09-21 | FTCH | -0.283% | -5.3% | 377 |
| TSRO@2012-06-28 |  | 0.266% | 5.0% | 1151 |
| CSIQ@2006-11-09 | CSIQ | 0.260% | 4.9% | 2091 |
| APLS@2017-11-09 | APLS | -0.258% | -4.8% | 154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.05358 | 88.3% | 4.7327% | 8.9% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.07517 | -40.3% | -3.0323% | -5.7% |  |
| 2020-06-10 | TCO@2004-01-02 | TCO | 0.14600 | -20.1% | -2.9298% | -5.5% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.03493 | 58.5% | 2.0423% | 3.8% |  |
| 2020-06-23 | MYOV@2016-10-27 | MYOV | -0.11719 | 14.3% | -1.6761% | -3.1% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.04002 | -41.8% | -1.6734% | -3.1% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.05579 | -29.4% | -1.6386% | -3.1% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.04642 | -33.0% | -1.5299% | -2.9% |  |
| 2019-03-06 | SLDB@2018-01-26 | SLDB | 0.16395 | -9.0% | -1.4781% | -2.8% |  |
| 2019-03-05 | SLDB@2018-01-26 | SLDB | 0.16145 | -8.8% | -1.4222% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 35% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 5.33% against 6.02%).
- Against the market: long side 2.16% a year (Sharpe 0.36), short side 3.87% (Sharpe 0.70; positive = its names lagged the market); long share 36%. Raw: long 8.94%, short -2.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 1.10% | 0.30 | 0.17 |
| mid | 6% | 0.35% | 0.07 | 0.28 |
| high | 76% | 4.58% | 1.02 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTLA@2013-05-22 | PTLA | -0.724% | -12.0% | 120 |
| MNK@2013-07-01 | MNK | -0.684% | -11.4% | 215 |
| PTCT@2013-06-20 | PTCT | 0.459% | 7.6% | 159 |
| AVII@2004-01-02 | SRPT | -0.414% | -6.9% | 144 |
| NKTR@2004-01-02 | NKTR | 0.414% | 6.9% | 176 |
| EPZM@2013-05-31 | EPZM | 0.404% | 6.7% | 172 |
| CSIQ@2006-11-09 | CSIQ | 0.370% | 6.1% | 470 |
| ALDR@2014-05-08 | ALDR | 0.367% | 6.1% | 60 |
| TSRO@2012-06-28 | TSRO | 0.348% | 5.8% | 174 |
| APLS@2017-11-09 | APLS | -0.342% | -5.7% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.05385 | 88.3% | 4.7568% | 7.9% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.10405 | -40.3% | -4.1974% | -7.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.03945 | 83.9% | 3.3098% | 5.5% |  |
| 2020-06-10 | TCO@2004-01-02 | TCO | 0.14370 | -20.1% | -2.8836% | -4.8% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.03885 | 58.5% | 2.2716% | 3.8% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.05136 | -41.8% | -2.1477% | -3.6% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | -0.04010 | 50.2% | -2.0114% | -3.3% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.06550 | -29.3% | 1.9160% | 3.2% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.05358 | -33.0% | -1.7661% | -2.9% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.03258 | 51.9% | 1.6899% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.01 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **17,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
