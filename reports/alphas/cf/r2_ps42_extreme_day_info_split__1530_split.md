# r2_ps42_extreme_day_info_split__1530_split

__1530 with day t (age 0) followed whatever its info, the split from age 1 on (NW2: big moves with or without news continue about a day).

Family PS, catalogue idea PS42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.17 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.01 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 22% / 38% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 14.9% |
| cost-model cost a year | 6.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.82% / 0.99% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 1.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.36 | 0.59 |
| residual Sharpe after momentum and reversal | 1.17 | 1.40 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 1.11 |
| rank IC x 100 | -0.03 | 0.05 |
| IC t-stat | -0.19 | 0.32 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.81 |
| Sharpe, gross, best-net half-life | 1.01 | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.45 |
| best-net half-life | 10 | 10 |
| style R² | 0.39 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.01 | **1.17** | 0.23 | -0.22 | 0.30 |
| unsmoothed (h0) | 0.36 | 0.36 | 0.07 | -0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.42 | -0.35 | -0.05 | 0.04 | -0.03 | -0.21 | 0.40 | 0.41 | -0.05 | 0.22 | -0.14 | -0.15 | 0.04 | -0.06 | 0.01 | 0.39 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.36 | -10.95% | 13.95% | 110.7% |
| 2 | -0.70 | 0.49 | -3.64% | 5.93% | 47.0% |
| 5 | -0.08 | 0.89 | -0.28% | 3.17% | 25.2% |
| 10 | 0.25 | 1.01 | 0.71% | 1.87% | 14.9% |
| 20 | 0.22 | 0.79 | 0.55% | 1.16% | 9.2% |
| 40 | -0.02 | 0.42 | -0.06% | 0.80% | 6.4% |
| 60 | -0.29 | 0.11 | -0.68% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.24 | 0.12 | 0.10 | 0.16 | 0.23 | 0.17 | 0.34 | 0.21 | 0.13 | 0.19 | -0.02 | 0.04 | 0.05 | 0.03 | -0.13 | -0.04 | 0.06 | 0.17 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.19 | 1.42 | 0.65 | 1.05 | -0.72 | 1.42 | 0.65 |
| 2023 | -0.24 | 0.60 | -0.15 | -0.21 | -1.60 | 0.60 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.01

- Top 1% of name-days: 94% of the gross P&L (22% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.68% against 2.84%).
- Against the market: long side 1.82% a year (Sharpe 0.96), short side 0.99% (Sharpe 0.39; positive = its names lagged the market); long share 65%. Raw: long 2.76%, short 0.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.15% | 0.76 | 0.32 |
| mid | 30% | 0.85% | 0.57 | 0.34 |
| high | 30% | 0.84% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.512% | 18.1% | 333 |
| RETA@2016-05-26 |  | -0.326% | -11.5% | 439 |
| APLS@2017-11-09 | APLS | 0.255% | 9.0% | 501 |
| PTGX@2016-08-11 | PTGX | 0.246% | 8.7% | 461 |
| EBIX@2004-01-02 | EBIX | -0.243% | -8.6% | 482 |
| AEHR@2004-01-02 | AEHR | 0.220% | 7.8% | 496 |
| RGEN@2004-01-02 | RGEN | 0.217% | 7.7% | 501 |
| FATE@2013-10-01 | FATE | 0.216% | 7.6% | 376 |
| LBIO@2015-02-26 | IOVA | -0.208% | -7.3% | 441 |
| PTCT@2013-06-20 | PTCT | 0.179% | 6.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00308 | 198.9% | -0.6132% | -10.9% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.00913 | -49.9% | 0.4561% | 8.1% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.00782 | 42.3% | -0.3305% | -5.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00227 | 124.8% | -0.2827% | -5.0% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00530 | 50.3% | 0.2665% | 4.7% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00429 | -61.5% | 0.2635% | 4.7% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | -0.00521 | -47.1% | 0.2452% | 4.4% |  |
| 2022-04-25 | AXSM@2015-11-19 | AXSM | 0.01058 | -22.0% | -0.2326% | -4.1% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00526 | -43.3% | 0.2276% | 4.0% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00321 | -61.8% | 0.1986% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 128% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 2.46% against 3.24%).
- Against the market: long side 5.13% a year (Sharpe 0.87), short side -1.88% (Sharpe -0.23; positive = its names lagged the market); long share 158%. Raw: long 6.19%, short -2.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.18% | 0.03 | 0.34 |
| mid | -38% | -1.24% | -0.25 | 0.33 |
| high | 133% | 4.30% | 0.89 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LBIO@2015-02-26 | IOVA | -1.825% | -56.3% | 55 |
| MORF@2019-06-27 | MORF | 1.241% | 38.3% | 7 |
| GOSS@2019-02-08 | GOSS | 1.179% | 36.3% | 36 |
| FRC@2010-12-09 |  | 1.131% | 34.9% | 37 |
| FCBP@2004-01-02 | PACW | 1.037% | 32.0% | 50 |
| BTAI@2018-03-08 | BTAI | -1.036% | -31.9% | 40 |
| RLAY@2020-07-16 | RLAY | -0.898% | -27.7% | 30 |
| APLS@2017-11-09 | APLS | 0.818% | 25.2% | 63 |
| ITEK@2015-02-18 | RCKT | -0.809% | -24.9% | 31 |
| AVXL@2015-10-28 | AVXL | -0.738% | -22.8% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-25 | MORF@2019-06-27 | MORF | -0.05721 | -36.9% | 2.1117% | 32.7% |  |
| 2023-12-28 | LBIO@2015-02-26 | IOVA | -0.09711 | 18.7% | -1.8132% | -28.1% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.04067 | 42.3% | -1.7187% | -26.7% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.03060 | -55.0% | 1.6831% | 26.1% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.04140 | -37.9% | 1.5694% | 24.3% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.02137 | -61.8% | 1.3214% | 20.5% |  |
| 2022-07-19 | MARA@2014-07-28 | MARA | 0.04103 | 32.2% | 1.3201% | 20.5% |  |
| 2022-12-29 | ITEK@2015-02-18 | RCKT | -0.17409 | 7.6% | -1.3155% | -20.4% |  |
| 2022-07-14 | GOSS@2019-02-08 | GOSS | 0.08074 | 16.2% | 1.3074% | 20.3% |  |
| 2023-11-30 | BMEA@2021-04-16 | BMEA | 0.07129 | 18.2% | 1.2972% | 20.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.29 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **2,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
