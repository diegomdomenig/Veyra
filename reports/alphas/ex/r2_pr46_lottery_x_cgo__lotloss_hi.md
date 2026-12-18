# r2_pr46_lottery_x_cgo__lotloss_hi

Minus Lot among names in the far-from-high half (252-session high).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 6.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 5.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.45.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.54 |
| residual Sharpe after momentum and reversal | 0.63 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.65 |
| rank IC x 100 | 0.39 | 0.60 |
| IC t-stat | 6.07 | 6.17 |
| P&L t-stat, gross, unsmoothed | 2.58 | 1.71 |
| Sharpe, gross, best-net half-life | 0.77 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.63** | -0.07 | 0.33 | 0.29 |
| unsmoothed (h0) | 0.89 | 0.63 | -0.07 | 0.33 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.17 | 0.01 | -0.01 | 0.08 | -0.32 | -0.22 | 0.00 | -0.04 | 0.18 | 0.19 | 0.26 | 0.16 | -0.11 | 0.24 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.89 | -0.62% | 2.49% | 19.8% |
| 2 | 0.10 | 0.86 | 0.21% | 1.39% | 11.0% |
| 5 | 0.22 | 0.84 | 0.44% | 1.00% | 7.9% |
| 10 | 0.25 | 0.77 | 0.47% | 0.75% | 5.9% |
| 20 | 0.17 | 0.61 | 0.30% | 0.55% | 4.4% |
| 40 | 0.03 | 0.41 | 0.06% | 0.43% | 3.4% |
| 60 | -0.05 | 0.31 | -0.09% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.36 | 0.37 | 0.36 | 0.36 | 0.37 | 0.30 | 0.29 | 0.28 | 0.26 | 0.26 | 0.25 | 0.23 | 0.20 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.31 | 0.63 | 2.31 | 0.63 | 2.00 | 1.33 |
| 2013 | 0.36 | -0.62 | -2.60 | -0.62 | -2.60 | -1.77 | -2.48 |
| 2014 | 0.63 | 1.26 | -0.39 | 1.26 | -0.39 | 0.58 | -0.05 |
| 2015 | 0.30 | 0.53 | -0.70 | 0.53 | -0.70 | 0.98 | 0.54 |
| 2016 | 0.83 | 3.35 | 1.87 | 3.35 | 1.87 | 3.43 | 2.84 |
| 2017 | 0.26 | -0.77 | -2.56 | -0.77 | -2.56 | -0.59 | -1.25 |
| 2018 | -0.02 | 0.31 | -1.28 | 0.31 | -1.28 | 0.43 | -0.16 |
| 2019 | 0.57 | 1.41 | -0.10 | 1.41 | -0.10 | 0.77 | 0.19 |
| 2020 | 0.26 | 1.42 | 0.87 | 1.42 | 0.87 | 1.27 | 0.93 |
| 2021 | 0.12 | -0.08 | -1.38 | -0.08 | -1.38 | 0.07 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.20% against 2.12%).
- Against the market: long side 1.53% a year (Sharpe 0.47), short side 0.59% (Sharpe 0.23; positive = its names lagged the market); long share 72%. Raw: long 9.41%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.70% | 0.53 | 0.38 |
| mid | 45% | 0.95% | 0.73 | 0.33 |
| high | 22% | 0.47% | 0.45 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.065% | -3.1% | 1515 |
| NFLX@2004-01-02 | NFLX | -0.053% | -2.5% | 1413 |
| MU@2004-01-02 | MU | -0.050% | -2.4% | 1643 |
| MNK@2013-07-01 | MNK | -0.049% | -2.3% | 1050 |
| EQT@2004-01-02 | EQT | -0.048% | -2.3% | 2069 |
| AVII@2004-01-02 | SRPT | 0.047% | 2.2% | 1713 |
| PTCT@2013-06-20 | PTCT | 0.047% | 2.2% | 1250 |
| WFR@2004-01-02 | SUNE | -0.046% | -2.2% | 471 |
| SM@2004-01-02 | SM | 0.046% | 2.2% | 1987 |
| MTDR@2012-02-02 | MTDR | -0.045% | -2.1% | 1464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00166 | 193.5% | -0.3217% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00139 | 230.9% | -0.3207% | -1.5% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00438 | 70.5% | 0.3088% | 1.5% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00401 | -61.9% | -0.2485% | -1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00262 | 88.3% | 0.2316% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00246 | 92.4% | 0.2270% | 1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00275 | -81.4% | -0.2235% | -1.1% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00165 | 130.4% | 0.2151% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00123 | 172.2% | -0.2112% | -1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00243 | 83.0% | 0.2019% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.40 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **28,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
