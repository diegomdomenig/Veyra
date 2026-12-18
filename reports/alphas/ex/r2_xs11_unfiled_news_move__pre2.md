# r2_xs11_unfiled_news_move__pre2

As (ii), also no 8-K in the two sessions before k (the article is not about a filing just made).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.10 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 38% / 22% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | 5.59% |
| daily turnover | 24.2% |
| cost-model cost a year | 18.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.98% / 5.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.88 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.72 |
| residual Sharpe after momentum and reversal | 1.10 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.83 |
| rank IC x 100 | 0.07 | 0.11 |
| IC t-stat | 1.45 | 2.10 |
| P&L t-stat, gross, unsmoothed | 2.77 | 2.33 |
| Sharpe, gross, best-net half-life | 1.12 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 | 0.56 |
| best-net half-life | 2 | 10 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.12 | **1.10** | -0.06 | 0.09 | 0.00 |
| unsmoothed (h0) | 0.86 | 0.84 | -0.05 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.04 | -0.03 | 0.03 | 0.04 | -0.03 | -0.03 | -0.04 | -0.02 | 0.05 | 0.04 | 0.04 | 0.02 | 0.02 | 0.01 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.86 | 1.77% | 5.60% | 44.4% |
| 2 | 0.71 | 1.12 | 5.59% | 3.05% | 24.2% |
| 5 | 0.70 | 1.04 | 4.61% | 2.03% | 16.1% |
| 10 | 0.65 | 0.95 | 3.42% | 1.36% | 10.8% |
| 20 | 0.51 | 0.78 | 2.15% | 0.88% | 7.0% |
| 40 | 0.27 | 0.52 | 0.92% | 0.61% | 4.8% |
| 60 | 0.23 | 0.47 | 0.75% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.11 | 0.11 | 0.13 | 0.06 | 0.09 | 0.09 | 0.06 | 0.07 | 0.04 | 0.06 | 0.07 | 0.05 | 0.07 | 0.07 | 0.08 | 0.01 | 0.01 | 0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.26 | -0.83 | -0.94 | -1.85 | -0.26 | -0.83 |
| 2013 | -0.18 | -1.04 | -1.70 | -1.11 | -2.15 | -1.04 | -1.70 |
| 2014 | 0.40 | 1.45 | 0.86 | 2.70 | 1.81 | 1.45 | 0.86 |
| 2015 | 0.21 | 1.18 | 0.64 | 1.73 | 0.92 | 1.18 | 0.64 |
| 2016 | 0.23 | 1.85 | 1.47 | 0.98 | 0.47 | 1.85 | 1.47 |
| 2017 | -0.10 | -0.52 | -1.02 | -1.89 | -2.71 | -0.52 | -1.02 |
| 2018 | 0.22 | 0.75 | 0.44 | 0.51 | -0.01 | 0.75 | 0.44 |
| 2019 | 0.11 | 2.78 | 2.50 | 2.59 | 2.08 | 2.78 | 2.50 |
| 2020 | 0.05 | 2.48 | 2.20 | 1.76 | 1.37 | 2.48 | 2.20 |
| 2021 | 0.03 | 1.17 | 0.77 | 1.59 | 0.95 | 1.17 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.12

- Top 1% of name-days: 85% of the gross P&L (38% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 8.26% against 8.87%).
- Against the market: long side 2.98% a year (Sharpe 0.46), short side 5.86% (Sharpe 1.00; positive = its names lagged the market); long share 34%. Raw: long 8.98%, short -0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 3.32% | 0.81 | 0.15 |
| mid | -3% | -0.30% | -0.06 | 0.26 |
| high | 66% | 5.85% | 1.17 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | 0.492% | 5.6% | 455 |
| PTLA@2013-05-22 | PTLA | -0.484% | -5.5% | 233 |
| RIMM@2004-01-02 | BB | -0.481% | -5.4% | 1297 |
| ALNY@2004-05-28 | ALNY | 0.464% | 5.2% | 1529 |
| EBIX@2004-01-02 | EBIX | 0.418% | 4.7% | 794 |
| SNCR@2006-06-15 | SNCR | 0.367% | 4.1% | 350 |
| SSRI@2004-01-02 | SSRM | 0.304% | 3.4% | 223 |
| ADXS@2013-10-17 | ADXS | 0.303% | 3.4% | 228 |
| SGMO@2004-01-02 | SGMO | 0.297% | 3.4% | 463 |
| FIVN@2014-04-04 | FIVN | 0.285% | 3.2% | 76 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.10972 | -41.8% | -4.5880% | -5.2% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07175 | 58.5% | 4.1953% | 4.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.06993 | 51.3% | 3.5860% | 4.0% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.05918 | 43.1% | 2.5488% | 2.9% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | -0.05674 | -39.9% | 2.2633% | 2.6% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.07040 | 32.0% | 2.2525% | 2.5% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.07039 | -29.4% | -2.0675% | -2.3% |  |
| 2020-01-10 | PTLA@2013-05-22 | PTLA | 0.05083 | -40.3% | -2.0505% | -2.3% |  |
| 2019-08-08 | SYMC@2004-01-02 | SYMC | 0.16302 | 12.3% | 2.0048% | 2.3% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.05920 | -33.0% | -1.9511% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 7.03% against 7.58%).
- Against the market: long side 2.49% a year (Sharpe 0.36), short side 5.04% (Sharpe 0.77; positive = its names lagged the market); long share 33%. Raw: long 8.30%, short -0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 2.63% | 0.58 | 0.14 |
| mid | -14% | -1.02% | -0.19 | 0.23 |
| high | 79% | 5.96% | 1.04 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 | TSRO | 0.592% | 7.8% | 78 |
| SNCR@2006-06-15 | SNCR | 0.492% | 6.5% | 29 |
| AGIO@2013-07-24 | AGIO | 0.436% | 5.8% | 47 |
| SGMO@2004-01-02 | SGMO | 0.431% | 5.7% | 54 |
| EBIX@2004-01-02 | EBIX | 0.393% | 5.2% | 66 |
| AVII@2004-01-02 | SRPT | -0.391% | -5.2% | 54 |
| SSRI@2004-01-02 | SSRM | 0.384% | 5.1% | 45 |
| DB@2004-01-02 | DB | -0.381% | -5.0% | 281 |
| ADXS@2013-10-17 | ADXS | 0.375% | 5.0% | 65 |
| RIMM@2004-01-02 | BB | -0.371% | -4.9% | 277 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.11652 | -41.8% | -4.8725% | -6.4% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07679 | 58.5% | 4.4904% | 5.9% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.15065 | 26.3% | -3.9600% | -5.2% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.06960 | 51.3% | 3.5692% | 4.7% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.07459 | 40.9% | 3.0472% | 4.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.04691 | -59.5% | -2.7921% | -3.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.05929 | 43.1% | 2.5536% | 3.4% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.07703 | -33.0% | -2.5390% | -3.4% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.05849 | -43.2% | 2.5267% | 3.3% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.07328 | 32.0% | 2.3447% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.03 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **16,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
