# r2_pr46_lottery_x_cgo__lot_ctrl

Control: minus Lot (the lottery composite alone).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / -11% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.35 |
| residual Sharpe after momentum and reversal | 0.45 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.43 |
| rank IC x 100 | 0.34 | 0.72 |
| IC t-stat | 3.65 | 5.15 |
| P&L t-stat, gross, unsmoothed | 1.90 | 1.08 |
| Sharpe, gross, best-net half-life | 0.63 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.08 |
| best-net half-life | 5 | 5 |
| style R² | 0.47 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.45** | -0.16 | 0.37 | 0.49 |
| unsmoothed (h0) | 0.69 | 0.45 | -0.16 | 0.37 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.22 | -0.17 | -0.03 | 0.02 | 0.14 | -0.47 | -0.33 | -0.07 | -0.20 | 0.25 | 0.30 | 0.29 | 0.23 | -0.14 | 0.47 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.69 | -0.81% | 2.11% | 16.7% |
| 2 | -0.00 | 0.67 | -0.00% | 1.12% | 8.9% |
| 5 | 0.07 | 0.63 | 0.14% | 0.81% | 6.5% |
| 10 | 0.05 | 0.52 | 0.09% | 0.62% | 4.9% |
| 20 | -0.07 | 0.32 | -0.12% | 0.47% | 3.7% |
| 40 | -0.21 | 0.12 | -0.39% | 0.37% | 2.9% |
| 60 | -0.28 | 0.03 | -0.53% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.31 | 0.31 | 0.30 | 0.29 | 0.27 | 0.24 | 0.25 | 0.25 | 0.21 | 0.22 | 0.17 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.11 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.30 | -0.66 | 1.30 | -0.66 | 1.27 | 0.43 |
| 2013 | 0.16 | -1.34 | -3.47 | -1.34 | -3.47 | -1.77 | -2.66 |
| 2014 | 0.56 | 0.98 | -0.96 | 0.98 | -0.96 | 0.80 | -0.04 |
| 2015 | 0.03 | 0.04 | -1.33 | 0.04 | -1.33 | 0.21 | -0.38 |
| 2016 | 1.00 | 3.71 | 1.87 | 3.71 | 1.87 | 3.75 | 2.93 |
| 2017 | 0.25 | -0.46 | -2.24 | -0.46 | -2.24 | -0.75 | -1.54 |
| 2018 | -0.19 | -0.10 | -1.62 | -0.10 | -1.62 | -0.12 | -0.79 |
| 2019 | 0.49 | 1.04 | -0.57 | 1.04 | -0.57 | 1.20 | 0.52 |
| 2020 | 0.43 | 1.43 | 0.98 | 1.43 | 0.98 | 1.25 | 0.97 |
| 2021 | 0.18 | 0.21 | -1.11 | 0.21 | -1.11 | 0.18 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.58% against 1.55%).
- Against the market: long side 1.03% a year (Sharpe 0.78), short side 0.53% (Sharpe 0.45; positive = its names lagged the market); long share 66%. Raw: long 8.89%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.41% | 0.44 | 0.33 |
| mid | 51% | 0.79% | 0.78 | 0.33 |
| high | 23% | 0.35% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBX@2004-01-02 | GBX | 0.033% | 2.1% | 2517 |
| WTW@2004-01-02 | WW | -0.033% | -2.1% | 2411 |
| ANGI@2011-11-17 | ANGI | -0.032% | -2.0% | 1853 |
| GNRC@2010-02-11 | GNRC | -0.031% | -2.0% | 2400 |
| LOGI@2004-01-02 | LOGI | -0.029% | -1.9% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.028% | 1.8% | 1645 |
| MNK@2013-07-01 | MNK | -0.028% | -1.8% | 1122 |
| NFLX@2004-01-02 | NFLX | -0.027% | -1.8% | 2517 |
| OAS@2010-06-17 | OAS | -0.027% | -1.7% | 1875 |
| WFR@2004-01-02 | SUNE | -0.026% | -1.7% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1487% | -1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00207 | 70.5% | 0.1461% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1429% | -0.9% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00217 | -61.9% | -0.1343% | -0.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00142 | 88.3% | 0.1254% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1193% | 0.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00127 | 92.4% | 0.1170% | 0.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00138 | -81.4% | -0.1122% | -0.7% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00060 | 172.2% | -0.1025% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00102 | 98.0% | -0.1000% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.32 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **27,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
