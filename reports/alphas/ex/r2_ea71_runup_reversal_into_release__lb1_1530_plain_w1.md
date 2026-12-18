# r2_ea71_runup_reversal_into_release__lb1_1530_plain_w1

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(1), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 25% / 25% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.54 |
| IC t-stat (Newey-West, 10 lags) | 5.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0155 / 4.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.13 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -7.27 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 69.1% |
| cost-model cost a year | 88.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.05% / 6.40% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 0.79 |
| residual Sharpe after momentum and reversal | 1.20 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.87 |
| rank IC x 100 | 0.44 | 0.43 |
| IC t-stat | 5.66 | 4.72 |
| P&L t-stat, gross, unsmoothed | 4.13 | 2.65 |
| Sharpe, gross, best-net half-life | 1.19 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.20** | -0.09 | 0.03 | 0.00 |
| unsmoothed (h0) | 1.19 | 1.20 | -0.09 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | -0.00 | 0.01 | 0.02 | 0.01 | -0.04 | -0.08 | -0.02 | -0.00 | 0.02 | 0.02 | -0.00 | 0.01 | -0.03 | 0.01 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 1.19 | 0.63% | 8.71% | 69.1% |
| 2 | -0.50 | 0.32 | -2.50% | 3.98% | 31.6% |
| 5 | -0.56 | 0.32 | -1.82% | 2.71% | 21.5% |
| 10 | -0.47 | 0.42 | -1.29% | 2.24% | 17.8% |
| 20 | -0.60 | -0.04 | -1.20% | 0.90% | 7.1% |
| 40 | -0.80 | -0.34 | -1.59% | 0.68% | 5.4% |
| 60 | -0.89 | -0.47 | -1.79% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.16 | -0.04 | 0.03 | -0.23 | -0.18 | -0.10 | -0.08 | -0.01 | 0.07 | 0.01 | -0.04 | 0.04 | 0.05 | -0.02 | -0.07 | -0.06 | -0.05 | 0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.41 | 1.69 | 0.71 | 1.69 | 0.71 | 1.69 | 0.71 |
| 2014 | 0.78 | 0.61 | -1.16 | 0.61 | -1.16 | 0.61 | -1.16 |
| 2015 | 0.65 | 1.53 | 0.26 | 1.53 | 0.26 | 1.53 | 0.26 |
| 2016 | 0.46 | 2.04 | 0.92 | 2.04 | 0.92 | 2.04 | 0.92 |
| 2017 | 0.31 | 1.24 | -0.10 | 1.24 | -0.10 | 1.24 | -0.10 |
| 2018 | -0.07 | -0.06 | -1.23 | -0.06 | -1.23 | -0.06 | -1.23 |
| 2019 | 0.18 | 1.08 | 0.13 | 1.08 | 0.13 | 1.08 | 0.13 |
| 2020 | 0.58 | 1.60 | 0.45 | 1.60 | 0.45 | 1.60 | 0.45 |
| 2021 | 0.67 | 1.57 | 0.37 | 1.57 | 0.37 | 1.57 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 61% of the gross P&L (25% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 9.60% against 9.45%).
- Against the market: long side 3.05% a year (Sharpe 0.49), short side 6.40% (Sharpe 1.08; positive = its names lagged the market); long share 32%. Raw: long 7.81%, short 1.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 4.14% | 0.75 | 0.14 |
| mid | 21% | 2.02% | 0.41 | 0.14 |
| high | 35% | 3.29% | 0.77 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.875% | 9.3% | 32 |
| SFIX@2017-11-17 | SFIX | -0.497% | -5.3% | 5 |
| URBN@2004-01-02 | URBN | -0.406% | -4.3% | 61 |
| HIBB@2004-01-02 | HIBB | 0.362% | 3.8% | 44 |
| SIG@2004-11-16 | SIG | 0.355% | 3.8% | 49 |
| STGS@2004-01-02 | SSI | 0.345% | 3.7% | 25 |
| NVEE@2013-09-30 | NVEE | 0.343% | 3.6% | 47 |
| CMTL@2004-01-02 | CMTL | 0.332% | 3.5% | 35 |
| XONE@2013-02-07 |  | 0.326% | 3.4% | 52 |
| FTCH@2018-09-21 | FTCH | 0.324% | 3.4% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.12963 | 43.1% | 5.5826% | 5.9% |  |
| 2020-12-04 | PD@2019-04-11 | PD | 0.15472 | 26.2% | 4.0544% | 4.3% |  |
| 2019-11-15 | FTCH@2018-09-21 | FTCH | 0.11679 | 29.3% | 3.4193% | 3.6% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | -0.09324 | -32.3% | 3.0094% | 3.2% |  |
| 2015-03-04 | BV@2012-02-24 | BV | 0.09766 | -29.4% | -2.8718% | -3.0% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | -0.10788 | 26.6% | -2.8668% | -3.0% |  |
| 2016-12-08 | CMTL@2004-01-02 | CMTL | -0.15419 | -17.3% | 2.6605% | 2.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.03966 | -64.0% | 2.5388% | 2.7% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.06462 | 39.2% | -2.5357% | -2.7% |  |
| 2015-11-19 | STGS@2004-01-02 | SSI | -0.08124 | -30.8% | 2.4985% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.34 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **70,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
