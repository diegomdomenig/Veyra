# r2_pr46_lottery_x_cgo__lotloss_g21

Minus Lot among CGO (21 sessions earlier) below the median.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.93 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 16% / -8% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.67 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 5.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.90% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.43.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.52 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.52 |
| residual Sharpe after momentum and reversal | 0.93 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.62 |
| rank IC x 100 | 0.38 | 0.56 |
| IC t-stat | 5.67 | 5.96 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.61 |
| Sharpe, gross, best-net half-life | 0.82 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.38 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.89 | **0.93** | -0.19 | 0.19 | 0.29 |
| unsmoothed (h0) | 0.82 | 0.60 | -0.14 | 0.38 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.22 | -0.14 | -0.01 | 0.00 | 0.13 | -0.46 | -0.22 | -0.05 | -0.15 | 0.24 | 0.27 | 0.28 | 0.21 | -0.14 | 0.38 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.82 | -0.60% | 2.40% | 19.0% |
| 2 | 0.16 | 0.87 | 0.35% | 1.35% | 10.7% |
| 5 | 0.29 | 0.89 | 0.61% | 0.98% | 7.8% |
| 10 | 0.32 | 0.82 | 0.62% | 0.74% | 5.9% |
| 20 | 0.22 | 0.63 | 0.42% | 0.54% | 4.3% |
| 40 | 0.08 | 0.43 | 0.15% | 0.41% | 3.3% |
| 60 | 0.01 | 0.33 | 0.01% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.35 | 0.35 | 0.36 | 0.34 | 0.33 | 0.28 | 0.30 | 0.30 | 0.28 | 0.28 | 0.26 | 0.26 | 0.25 | 0.26 | 0.27 | 0.23 | 0.23 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.17 | 1.34 | 2.02 | 0.27 | 1.84 | 1.17 |
| 2013 | 0.18 | -1.59 | -2.41 | -1.01 | -2.81 | -1.71 | -2.38 |
| 2014 | 0.59 | 0.61 | -0.18 | 0.87 | -0.79 | 0.40 | -0.24 |
| 2015 | 0.29 | 0.62 | 0.06 | 0.45 | -0.80 | 0.69 | 0.24 |
| 2016 | 0.84 | 3.43 | 2.70 | 2.97 | 1.43 | 3.42 | 2.83 |
| 2017 | 0.18 | -0.13 | -0.91 | -0.27 | -1.90 | -0.04 | -0.66 |
| 2018 | 0.08 | -0.06 | -0.74 | -0.07 | -1.48 | 0.17 | -0.37 |
| 2019 | 0.53 | 1.72 | 1.03 | 1.60 | 0.20 | 1.25 | 0.69 |
| 2020 | 0.33 | 1.36 | 1.03 | 1.38 | 0.89 | 1.32 | 1.01 |
| 2021 | 0.24 | 0.54 | -0.09 | 0.44 | -0.82 | 0.45 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.89

- Top 1% of name-days: 36% of the gross P&L (16% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.94% against 1.84%).
- Against the market: long side 0.82% a year (Sharpe 0.31), short side 1.01% (Sharpe 0.56; positive = its names lagged the market); long share 45%. Raw: long 8.69%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.86% | 0.77 | 0.34 |
| mid | 37% | 0.69% | 0.65 | 0.33 |
| high | 16% | 0.30% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.067% | 3.6% | 2150 |
| OAS@2010-06-17 | OAS | -0.051% | -2.8% | 1864 |
| ANGI@2011-11-17 | ANGI | -0.049% | -2.7% | 1789 |
| MNK@2013-07-01 | MNK | -0.045% | -2.4% | 1031 |
| TGI@2004-01-02 | TGI | 0.044% | 2.4% | 2517 |
| WFR@2004-01-02 | SUNE | -0.041% | -2.2% | 671 |
| ASPS@2009-08-10 | ASPS | 0.039% | 2.1% | 1957 |
| AEOS@2004-01-02 | AEO | -0.038% | -2.1% | 2517 |
| AMC@2013-12-18 | AMC | -0.037% | -2.0% | 1310 |
| FOE@2004-01-02 | FOE | -0.037% | -2.0% | 2204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00139 | 172.2% | -0.2388% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2289% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2176% | -1.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00249 | -81.4% | -0.2023% | -1.1% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00147 | 130.0% | 0.1914% | 1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00204 | 92.4% | 0.1889% | 1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00252 | 74.6% | 0.1876% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00147 | 120.1% | -0.1768% | -1.0% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | 0.00344 | 48.9% | 0.1681% | 0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00153 | 106.0% | -0.1625% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.15% against 2.05%).
- Against the market: long side 0.85% a year (Sharpe 0.30), short side 1.20% (Sharpe 0.58; positive = its names lagged the market); long share 42%. Raw: long 8.72%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.74% | 0.60 | 0.35 |
| mid | 49% | 1.00% | 0.83 | 0.33 |
| high | 15% | 0.31% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.065% | -3.1% | 1205 |
| AVII@2004-01-02 | SRPT | 0.059% | 2.9% | 1587 |
| OAS@2010-06-17 | OAS | -0.051% | -2.5% | 1568 |
| MNK@2013-07-01 | MNK | -0.050% | -2.4% | 859 |
| WFR@2004-01-02 | SUNE | -0.047% | -2.3% | 480 |
| ADS@2004-01-02 | ADS | -0.039% | -1.9% | 1717 |
| AMC@2013-12-18 | AMC | -0.038% | -1.9% | 989 |
| ECPG@2004-01-02 | ECPG | 0.037% | 1.8% | 1635 |
| CYBX@2004-01-02 | LIVN | 0.036% | 1.8% | 1540 |
| GBX@2004-01-02 | GBX | 0.035% | 1.7% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00146 | 193.5% | -0.2827% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2803% | -1.4% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00390 | -61.9% | -0.2416% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00130 | 172.2% | -0.2233% | -1.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00270 | -81.4% | -0.2201% | -1.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00232 | 92.4% | 0.2147% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00164 | 130.4% | 0.2143% | 1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00240 | 83.0% | 0.1988% | 1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00234 | 74.6% | 0.1743% | 0.9% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00240 | -71.8% | -0.1722% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.37 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **29,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
