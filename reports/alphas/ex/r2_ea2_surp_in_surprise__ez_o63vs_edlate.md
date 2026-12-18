# r2_ea2_surp_in_surprise__ez_o63vs_edlate

EA2 DIAGNOSTIC (decision 2, not tradable): __ez_own63_vs on records last edited more than two years after the release.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.08 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.01 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 28% / -21% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0075 / 5.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.75 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.49 |
| annual return, net of 5 bps | 1.53% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.99% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.99 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.67 | 0.67 |
| residual Sharpe after momentum and reversal | 1.08 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 1.00 |
| rank IC x 100 | 0.23 | 0.31 |
| IC t-stat | 4.76 | 5.47 |
| P&L t-stat, gross, unsmoothed | 2.23 | 2.04 |
| Sharpe, gross, best-net half-life | 1.02 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 | 0.79 |
| best-net half-life | 20 | 40 |
| style R² | 0.06 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.02 | **1.08** | 0.02 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.71 | 0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | -0.15 | 0.09 | -0.02 | -0.01 | 0.03 | 0.13 | 0.07 | 0.03 | -0.01 | -0.07 | 0.05 | -0.01 | -0.01 | 0.06 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.67 | 0.60% | 0.75% | 6.0% |
| 2 | 0.53 | 0.85 | 1.15% | 0.49% | 3.9% |
| 5 | 0.67 | 0.97 | 1.44% | 0.41% | 3.3% |
| 10 | 0.74 | 1.02 | 1.53% | 0.37% | 3.0% |
| 20 | 0.75 | 1.02 | 1.53% | 0.34% | 2.7% |
| 40 | 0.75 | 1.02 | 1.48% | 0.32% | 2.6% |
| 60 | 0.74 | 1.02 | 1.43% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.23 | 0.26 | 0.28 | 0.29 | 0.29 | 0.28 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.28 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.31 | 0.30 | 0.00 | 0.39 | -0.12 | 0.30 | 0.00 |
| 2014 | 0.42 | 1.93 | 1.36 | 1.88 | 0.92 | 1.93 | 1.36 |
| 2015 | 0.31 | 1.74 | 1.32 | 0.93 | 0.25 | 1.74 | 1.32 |
| 2016 | 0.00 | 0.88 | 0.51 | 0.20 | -0.42 | 0.88 | 0.51 |
| 2017 | 0.35 | 1.63 | 1.28 | 1.61 | 1.08 | 1.63 | 1.28 |
| 2018 | 0.20 | 1.47 | 1.11 | 1.13 | 0.56 | 1.47 | 1.11 |
| 2019 | 0.21 | 0.71 | 0.41 | 0.55 | 0.05 | 0.71 | 0.41 |
| 2020 | -0.09 | -0.00 | -0.21 | -0.51 | -0.79 | -0.00 | -0.21 |
| 2021 | 0.37 | 2.72 | 2.49 | 2.02 | 1.67 | 2.72 | 2.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.02

- Top 1% of name-days: -1% of the gross P&L (28% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 2.04% against 2.09%).
- Against the market: long side 1.99% a year (Sharpe 0.90), short side 0.10% (Sharpe 0.05; positive = its names lagged the market); long share 95%. Raw: long 8.37%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.29% | 0.97 | 0.22 |
| mid | 17% | 0.35% | 0.28 | 0.25 |
| high | 22% | 0.45% | 0.32 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.275% | -13.2% | 2115 |
| BLDR@2005-06-22 | BLDR | 0.261% | 12.5% | 1595 |
| ARES@2014-05-02 | ARES | -0.227% | -10.8% | 775 |
| MELI@2007-08-10 | MELI | -0.196% | -9.4% | 2053 |
| COO@2004-01-02 | COO | -0.191% | -9.1% | 2146 |
| SPLK@2012-04-19 | SPLK | -0.191% | -9.1% | 2146 |
| CMN@2004-01-02 |  | 0.188% | 9.0% | 2019 |
| MXL@2010-03-24 | MXL | 0.187% | 9.0% | 1552 |
| GRMN@2004-01-02 | GRMN | 0.187% | 8.9% | 2121 |
| PANW@2012-07-20 | PANW | -0.186% | -8.9% | 2038 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-26 | SPLK@2012-04-19 | SPLK | -0.17626 | 4.6% | -0.8181% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00360 | 168.1% | -0.6057% | -2.9% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | 0.01129 | 47.6% | 0.5376% | 2.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00825 | 62.4% | 0.5142% | 2.5% |  |
| 2013-06-27 | CMN@2004-01-02 | CMN | 0.17375 | 2.8% | 0.4948% | 2.4% |  |
| 2013-07-11 | LEN@2004-01-02 | LEN | 0.05815 | 8.3% | 0.4846% | 2.3% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00853 | -54.9% | 0.4680% | 2.2% |  |
| 2013-06-26 | ADBE@2004-01-02 | ADBE | 0.15025 | 3.0% | 0.4436% | 2.1% |  |
| 2020-03-16 | ELF@2016-09-22 | ELF | 0.02077 | -21.3% | -0.4417% | -2.1% |  |
| 2020-03-09 | NOI@2004-01-02 | NOV | -0.01477 | -29.0% | 0.4275% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 3% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.53% against 1.57%).
- Against the market: long side 1.62% a year (Sharpe 0.71), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.00%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.31% | 0.86 | 0.23 |
| mid | 14% | 0.21% | 0.15 | 0.25 |
| high | 3% | 0.05% | 0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.389% | -24.8% | 1701 |
| BLDR@2005-06-22 | BLDR | 0.278% | 17.7% | 1474 |
| MELI@2007-08-10 | MELI | -0.267% | -17.0% | 831 |
| LRCX@2004-01-02 | LRCX | 0.264% | 16.8% | 1994 |
| ELF@2016-09-22 | ELF | 0.245% | 15.7% | 576 |
| PAMT@2012-03-22 | HEAR | 0.233% | 14.8% | 751 |
| MXL@2010-03-24 | MXL | 0.210% | 13.4% | 1460 |
| MSTR@2004-01-02 | MSTR | -0.190% | -12.1% | 1860 |
| ARES@2014-05-02 | ARES | -0.189% | -12.0% | 748 |
| ANET@2014-06-06 | ANET | 0.178% | 11.3% | 1558 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00418 | 168.1% | -0.7030% | -4.5% |  |
| 2013-06-26 | SPLK@2012-04-19 | SPLK | -0.14357 | 4.6% | -0.6664% | -4.3% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00994 | 62.4% | 0.6199% | 4.0% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | 0.01232 | 47.6% | 0.5864% | 3.7% |  |
| 2020-03-20 | CENTA@2007-02-06 | CENTA | -0.02523 | -20.3% | 0.5126% | 3.3% |  |
| 2013-06-27 | LEN@2004-01-02 | LEN | 0.12468 | 3.8% | 0.4744% | 3.0% |  |
| 2020-03-09 | NOI@2004-01-02 | NOV | -0.01627 | -29.0% | 0.4711% | 3.0% |  |
| 2013-06-27 | HOV@2004-01-02 | HOV | -0.12468 | 3.6% | -0.4509% | -2.9% |  |
| 2013-07-11 | LEN@2004-01-02 | LEN | 0.05020 | 8.3% | 0.4183% | 2.7% |  |
| 2020-05-06 | MELI@2007-08-10 | MELI | -0.02121 | 19.6% | -0.4165% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.16 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **22,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
