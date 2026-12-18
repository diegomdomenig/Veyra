# r2_ps45_rule201_trigger_daily__1530_exp_f1

__1530_exp with a floor of 1 event name a session.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.57** |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.61 / 1.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.25 / 2.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 55% / 4% |
| rank IC (1 session ahead), mean | -0.0069 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.70 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.80 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | -1.01 |
| Sharpe, net of the cost model ($100M) | -6.05 |
| annual return, net of 5 bps | 2.40% |
| daily turnover | 41.6% |
| cost-model cost a year | 40.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / 8.01% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.57 | 1.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.57 | 1.52 |
| residual Sharpe after momentum and reversal | 1.61 | 1.61 |
| Sharpe, gross, returns clipped at ±30% | 2.25 | 2.02 |
| rank IC x 100 | -0.69 | -0.04 |
| IC t-stat | -2.70 | -0.20 |
| P&L t-stat, gross, unsmoothed | 4.80 | 4.58 |
| Sharpe, gross, best-net half-life | 1.48 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.45 |
| best-net half-life | 2 | 2 |
| style R² | 0.13 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.57 | **1.61** | 0.09 | -0.22 | 0.01 |
| unsmoothed (h0) | 1.57 | 1.61 | 0.09 | -0.22 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | -0.18 | 0.02 | 0.08 | -0.19 | -0.02 | 0.19 | 0.02 | -0.05 | -0.07 | -0.05 | 0.09 | -0.04 | -0.00 | 0.13 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 1.57 | 2.28% | 17.57% | 139.4% |
| 2 | 0.45 | 1.48 | 2.40% | 5.24% | 41.6% |
| 5 | 0.22 | 0.90 | 0.99% | 2.74% | 21.7% |
| 10 | 0.03 | 0.52 | 0.10% | 1.77% | 14.0% |
| 20 | -0.12 | 0.26 | -0.48% | 1.26% | 10.0% |
| 40 | -0.14 | 0.17 | -0.58% | 1.01% | 8.0% |
| 60 | -0.11 | 0.17 | -0.48% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.69 | -0.81 | -0.67 | -0.74 | -0.80 | -0.81 | -0.43 | -0.64 | -0.84 | -0.71 | -0.96 | -0.81 | -0.53 | -0.66 | -0.80 | -0.83 | -0.65 | -0.72 | -0.74 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.33 | 2.10 | -0.09 | 2.10 | -0.09 | 0.81 | -0.19 |
| 2013 | -0.68 | 2.04 | 0.10 | 2.04 | 0.10 | 2.89 | 1.84 |
| 2014 | -1.47 | 2.33 | 0.28 | 2.33 | 0.28 | 3.00 | 1.93 |
| 2015 | -1.36 | 4.11 | 2.29 | 4.11 | 2.29 | 3.13 | 2.12 |
| 2016 | 1.30 | 0.49 | -1.12 | 0.49 | -1.12 | 0.47 | -0.71 |
| 2017 | -0.42 | 2.93 | 0.91 | 2.93 | 0.91 | 1.96 | 0.70 |
| 2018 | -0.41 | 4.28 | 1.93 | 4.28 | 1.93 | 0.58 | -0.75 |
| 2019 | -0.36 | 0.33 | -0.36 | 0.33 | -0.36 | 1.45 | 0.37 |
| 2020 | 0.23 | 0.53 | -1.23 | 0.53 | -1.23 | 1.30 | 0.31 |
| 2021 | -2.43 | 1.68 | 0.64 | 1.68 | 0.64 | -0.00 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.57

- Top 1% of name-days: 86% of the gross P&L (55% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 2.25 (return a year 20.71% against 20.09%).
- Against the market: long side 0.12% a year (Sharpe 0.03), short side 19.98% (Sharpe 1.48; positive = its names lagged the market); long share 1%. Raw: long 7.37%, short 12.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 9.40% | 0.97 | 0.34 |
| mid | 41% | 8.28% | 1.11 | 0.34 |
| high | 12% | 2.42% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -2.469% | -12.3% | 1713 |
| BBIO@2019-06-27 | BBIO | 1.438% | 7.2% | 290 |
| AVII@2004-01-02 | SRPT | -1.039% | -5.2% | 2262 |
| ZFGN@2014-06-19 | ZFGN | 0.523% | 2.6% | 246 |
| SNTA@2007-02-06 | MDGL | 0.440% | 2.2% | 1292 |
| APPY@2007-08-28 | RIOT | 0.427% | 2.1% | 435 |
| NVAX@2004-01-02 | NVAX | 0.391% | 1.9% | 957 |
| OSTK@2004-01-02 | OSTK | 0.388% | 1.9% | 2112 |
| AXK@2004-01-02 | AXDX | 0.371% | 1.8% | 1284 |
| FRED@2004-01-02 | FRED | 0.367% | 1.8% | 1366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.18750 | 130.4% | -24.4545% | -12.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.20383 | -72.0% | 14.6727% | 7.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09546 | 73.9% | -7.0499% | -3.5% |  |
| 2020-11-23 | FD@2004-01-02 | M | -0.26169 | 15.0% | -3.9326% | -2.0% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.05721 | -60.6% | 3.4655% | 1.7% |  |
| 2016-05-25 | AVII@2004-01-02 | SRPT | -0.11301 | 26.6% | -3.0092% | -1.5% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.07434 | -40.1% | 2.9826% | 1.5% |  |
| 2021-08-25 | MOXC@2016-11-15 | MOXC | -0.22114 | 13.1% | -2.8940% | -1.4% |  |
| 2012-03-14 | UXG@2006-12-11 | MUX | -0.31947 | -8.9% | 2.8413% | 1.4% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.22135 | 12.5% | -2.7764% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.51 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **47,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
