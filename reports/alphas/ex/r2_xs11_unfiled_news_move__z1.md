# r2_xs11_unfiled_news_move__z1

As (ii) with |z[k]| >= 1.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 14% / 34% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 1.78% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.74 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.69 | 0.54 |
| residual Sharpe after momentum and reversal | 0.63 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.68 |
| rank IC x 100 | 0.09 | 0.07 |
| IC t-stat | 2.38 | 1.63 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.70 |
| Sharpe, gross, best-net half-life | 0.65 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.46 |
| best-net half-life | 10 | 40 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.63** | 0.02 | 0.14 | 0.01 |
| unsmoothed (h0) | 0.69 | 0.63 | 0.02 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.04 | -0.08 | 0.05 | 0.07 | -0.10 | -0.06 | -0.05 | -0.06 | 0.07 | 0.06 | 0.04 | 0.04 | -0.01 | 0.03 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.69 | -1.22% | 5.67% | 45.0% |
| 2 | -0.03 | 0.57 | -0.18% | 3.19% | 25.3% |
| 5 | 0.18 | 0.69 | 0.84% | 2.13% | 16.9% |
| 10 | 0.22 | 0.65 | 0.86% | 1.43% | 11.4% |
| 20 | 0.18 | 0.55 | 0.59% | 0.93% | 7.4% |
| 40 | 0.13 | 0.45 | 0.36% | 0.65% | 5.1% |
| 60 | 0.10 | 0.40 | 0.27% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.07 | -0.01 | -0.01 | 0.04 | 0.04 | 0.02 | 0.02 | 0.04 | 0.03 | 0.06 | 0.01 | 0.06 | 0.05 | 0.02 | -0.00 | 0.01 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.37 | -1.51 | -0.37 | -1.51 | 0.18 | -0.39 |
| 2013 | 0.02 | -0.17 | -1.41 | -0.17 | -1.41 | -0.70 | -1.29 |
| 2014 | 0.19 | 1.15 | 0.05 | 1.15 | 0.05 | 0.38 | -0.20 |
| 2015 | 0.22 | 1.33 | 0.23 | 1.33 | 0.23 | -0.17 | -0.69 |
| 2016 | 0.24 | 0.13 | -0.60 | 0.13 | -0.60 | 2.39 | 2.04 |
| 2017 | -0.01 | -0.88 | -1.85 | -0.88 | -1.85 | 0.15 | -0.28 |
| 2018 | 0.07 | 0.14 | -0.69 | 0.14 | -0.69 | 0.17 | -0.23 |
| 2019 | 0.25 | 2.16 | 1.46 | 2.16 | 1.46 | 1.51 | 1.14 |
| 2020 | -0.18 | 1.34 | 0.68 | 1.34 | 0.68 | 1.02 | 0.66 |
| 2021 | 0.12 | 1.22 | 0.29 | 1.22 | 0.29 | 0.37 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 43% of the gross P&L (14% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 4.71% against 4.70%).
- Against the market: long side 1.99% a year (Sharpe 0.35), short side 2.66% (Sharpe 0.50; positive = its names lagged the market); long share 43%. Raw: long 9.41%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 2.33% | 0.59 | 0.17 |
| mid | 31% | 1.47% | 0.34 | 0.26 |
| high | 19% | 0.90% | 0.21 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALDR@2014-05-08 | ALDR | 0.531% | 11.3% | 40 |
| ALNY@2004-05-28 | ALNY | 0.421% | 9.0% | 428 |
| SNCR@2006-06-15 | SNCR | 0.379% | 8.1% | 40 |
| TSLA@2010-06-29 | TSLA | -0.378% | -8.0% | 696 |
| AVII@2004-01-02 | SRPT | -0.328% | -7.0% | 232 |
| SGMO@2004-01-02 | SGMO | 0.326% | 6.9% | 129 |
| SRNE@2013-10-25 | SRNE | 0.319% | 6.8% | 98 |
| NKTR@2004-01-02 | NKTR | 0.316% | 6.7% | 180 |
| INFN@2007-06-07 | INFN | 0.303% | 6.5% | 39 |
| RIMM@2004-01-02 | BB | -0.278% | -5.9% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.04381 | 83.9% | 3.6757% | 7.8% |  |
| 2016-11-03 | PTCT@2013-06-20 | PTCT | 0.07535 | -33.0% | -2.4837% | -5.3% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.07070 | -29.3% | 2.0680% | 4.4% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.04745 | -41.8% | -1.9843% | -4.2% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | -0.04935 | 40.1% | -1.9796% | -4.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.03124 | -62.3% | -1.9465% | -4.1% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.05991 | 32.0% | 1.9170% | 4.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.01803 | 103.9% | -1.8725% | -4.0% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | -0.04294 | -43.2% | 1.8550% | 4.0% |  |
| 2020-08-18 | ALEC@2019-02-07 | ALEC | 0.21978 | -7.7% | -1.6906% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **16,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
