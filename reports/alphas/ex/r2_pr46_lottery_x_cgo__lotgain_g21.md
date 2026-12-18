# r2_pr46_lottery_x_cgo__lotgain_g21

Minus Lot among CGO (21 sessions earlier) above the median.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 11% / -15% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.18 |
| residual Sharpe after momentum and reversal | 0.23 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.23 |
| rank IC x 100 | 0.11 | 0.28 |
| IC t-stat | 1.77 | 3.07 |
| P&L t-stat, gross, unsmoothed | 1.38 | 0.56 |
| Sharpe, gross, best-net half-life | 0.29 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.38 |
| best-net half-life | 5 | 5 |
| style R² | 0.41 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.23** | -0.16 | 0.32 | 0.42 |
| unsmoothed (h0) | 0.47 | 0.23 | -0.16 | 0.32 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.19 | -0.15 | -0.02 | 0.02 | 0.12 | -0.46 | -0.27 | -0.07 | -0.23 | 0.24 | 0.26 | 0.25 | 0.20 | -0.14 | 0.41 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.47 | -1.70% | 2.47% | 19.6% |
| 2 | -0.43 | 0.39 | -0.84% | 1.35% | 10.8% |
| 5 | -0.38 | 0.29 | -0.69% | 0.96% | 7.6% |
| 10 | -0.39 | 0.15 | -0.70% | 0.71% | 5.6% |
| 20 | -0.47 | -0.03 | -0.83% | 0.52% | 4.1% |
| 40 | -0.56 | -0.19 | -0.97% | 0.39% | 3.1% |
| 60 | -0.58 | -0.24 | -1.01% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.09 | 0.08 | 0.05 | 0.04 | 0.02 | 0.06 | 0.07 | 0.05 | 0.06 | 0.04 | 0.05 | 0.03 | 0.03 | 0.00 | 0.01 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.29 | -1.91 | 0.29 | -1.91 | 0.07 | -0.91 |
| 2013 | 0.15 | -0.43 | -2.86 | -0.43 | -2.86 | -0.82 | -1.92 |
| 2014 | 0.27 | 1.16 | -0.95 | 1.16 | -0.95 | 1.19 | 0.24 |
| 2015 | -0.15 | -0.43 | -2.29 | -0.43 | -2.29 | -0.36 | -1.14 |
| 2016 | 0.42 | 2.31 | 0.27 | 2.31 | 0.27 | 2.14 | 1.14 |
| 2017 | 0.14 | -0.27 | -2.51 | -0.27 | -2.51 | -0.63 | -1.66 |
| 2018 | -0.33 | -0.28 | -2.03 | -0.28 | -2.03 | -0.14 | -0.94 |
| 2019 | 0.17 | -0.30 | -2.13 | -0.30 | -2.13 | -0.04 | -0.82 |
| 2020 | 0.17 | 1.40 | 0.86 | 1.40 | 0.86 | 1.03 | 0.71 |
| 2021 | 0.08 | -0.02 | -1.52 | -0.02 | -1.52 | -0.45 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 81% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.97% against 1.02%).
- Against the market: long side 0.90% a year (Sharpe 0.44), short side 0.13% (Sharpe 0.05; positive = its names lagged the market); long share 88%. Raw: long 8.77%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.23% | 0.27 | 0.30 |
| mid | 48% | 0.49% | 0.45 | 0.33 |
| high | 29% | 0.29% | 0.27 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOGI@2004-01-02 | LOGI | -0.046% | -4.5% | 2005 |
| ACAD@2004-05-27 | ACAD | 0.042% | 4.1% | 1024 |
| NVAX@2004-01-02 | NVAX | 0.041% | 4.0% | 618 |
| OFG@2004-01-02 | OFG | -0.041% | -4.0% | 1394 |
| GNRC@2010-02-11 | GNRC | -0.040% | -3.9% | 1729 |
| SQ@2015-11-19 | SQ | -0.038% | -3.7% | 683 |
| TSLA@2010-06-29 | TSLA | -0.038% | -3.7% | 1217 |
| WFR@2004-01-02 | SUNE | -0.037% | -3.7% | 441 |
| PTCT@2013-06-20 | PTCT | 0.036% | 3.5% | 905 |
| NVDA@2004-01-02 | NVDA | -0.034% | -3.3% | 1514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00377 | -61.9% | -0.2334% | -2.3% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00303 | 70.5% | 0.2137% | 2.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00230 | 88.3% | 0.2035% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00212 | 92.4% | 0.1959% | 1.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00184 | 98.0% | -0.1805% | -1.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00274 | -64.0% | -0.1754% | -1.7% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00270 | 58.5% | 0.1581% | 1.6% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.00285 | 55.2% | 0.1575% | 1.5% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | 0.00396 | 37.3% | 0.1479% | 1.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00206 | 71.5% | -0.1470% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.06 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **29,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
