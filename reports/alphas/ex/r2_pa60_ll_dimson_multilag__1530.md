# r2_pa60_ll_dimson_multilag__1530

PA60 (industry + cluster) with lag 1 added: the fit on lags 1-4, and b_1 x the aggregate's return from the close of t-1 to 15:30 of t.

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 13% / -17% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -14.29 |
| Sharpe, net, traded one session later | -1.43 |
| Sharpe, net of the cost model ($100M) | -4.30 |
| annual return, net of 5 bps | -2.62% |
| daily turnover | 18.3% |
| cost-model cost a year | 7.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.39 |
| residual Sharpe after momentum and reversal | 0.27 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.39 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.83 | 1.88 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.21 |
| Sharpe, gross, best-net half-life | -0.04 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.52 | -1.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.27** | -0.00 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.33 | 0.27 | -0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.03 | -0.02 | 0.02 | -0.05 | 0.07 | 0.03 | 0.00 | 0.05 | -0.03 | -0.06 | -0.02 | -0.06 | -0.00 | 0.02 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.29 | 0.33 | -17.02% | 17.16% | 136.2% |
| 2 | -8.15 | 0.03 | -10.32% | 10.11% | 80.2% |
| 5 | -5.34 | 0.08 | -7.10% | 6.96% | 55.2% |
| 10 | -3.71 | 0.14 | -5.15% | 5.10% | 40.5% |
| 20 | -2.53 | 0.12 | -3.75% | 3.67% | 29.2% |
| 40 | -1.76 | 0.06 | -2.84% | 2.70% | 21.4% |
| 60 | -1.52 | -0.04 | -2.62% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.01 | -0.00 | 0.02 | 0.05 | -0.01 | 0.07 | 0.06 | -0.00 | 0.04 | 0.06 | 0.05 | 0.00 | -0.06 | 0.08 | 0.05 | 0.08 | -0.05 | 0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.74 | -16.41 | 0.74 | -16.41 | 0.51 | -1.36 |
| 2013 | 0.05 | 0.34 | -19.03 | 0.34 | -19.03 | 0.55 | -1.77 |
| 2014 | 0.12 | -0.29 | -16.29 | -0.29 | -16.29 | -0.72 | -1.66 |
| 2015 | -0.06 | 0.83 | -14.01 | 0.83 | -14.01 | 0.37 | -0.77 |
| 2016 | 0.04 | 0.31 | -13.47 | 0.31 | -13.47 | -0.61 | -2.29 |
| 2017 | 0.11 | -0.24 | -15.61 | -0.24 | -15.61 | -1.59 | -3.67 |
| 2018 | 0.02 | -0.26 | -16.53 | -0.26 | -16.53 | 0.28 | -1.50 |
| 2019 | 0.01 | -0.22 | -15.35 | -0.22 | -15.35 | 1.29 | -0.22 |
| 2020 | 0.20 | 1.04 | -8.77 | 1.04 | -8.77 | -1.26 | -2.56 |
| 2021 | 0.15 | 0.63 | -15.09 | 0.63 | -15.09 | 1.33 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 25% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.38% against 0.39%).
- Against the market: long side 0.39% a year (Sharpe 0.47), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.27%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.63% | 0.76 | 0.33 |
| mid | -5% | -0.02% | -0.03 | 0.33 |
| high | -56% | -0.22% | -0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.046% | -11.8% | 2145 |
| LE@2014-04-07 | LE | 0.040% | 10.2% | 1564 |
| ADPT@2014-06-25 | ADPT | 0.035% | 8.9% | 308 |
| WRLD@2004-01-02 | WRLD | -0.034% | -8.8% | 2469 |
| MNTA@2004-06-22 | MNTA | 0.032% | 8.2% | 2164 |
| ITMN@2004-01-02 | ITMN | -0.032% | -8.2% | 678 |
| X@2004-01-02 | X | -0.031% | -8.0% | 2517 |
| PCG@2004-01-02 | PCG | -0.031% | -8.0% | 2424 |
| CTMX@2015-10-08 | CTMX | 0.030% | 7.6% | 785 |
| THC@2004-01-02 | THC | -0.029% | -7.5% | 2406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00196 | 170.8% | -0.3344% | -8.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00128 | 193.5% | 0.2477% | 6.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00127 | 151.2% | -0.1914% | -4.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00261 | -68.0% | 0.1775% | 4.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1683% | -4.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1596% | 4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1546% | -4.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00128 | 114.4% | 0.1468% | 3.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00140 | 95.1% | 0.1331% | 3.4% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.00257 | 51.8% | 0.1328% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **90,421**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
