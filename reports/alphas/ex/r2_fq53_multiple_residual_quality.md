# r2_fq53_multiple_residual_quality

Minus the residual of ln(EV / TTM revenue) from a monthly cross-sectional Huber fit on gross margin, operating margin, a loss dummy, revenue growth, R&D / revenue, ln assets, debt / assets, gross-margin instability (FQ23) and 2-digit SIC dummies; recomputed daily with the current EV and the latest fit; ex-financials (variant a).

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / -83% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.21 |
| residual Sharpe after momentum and reversal | 0.49 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.19 |
| rank IC x 100 | -0.24 | -0.43 |
| IC t-stat | -1.46 | -2.10 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.64 |
| Sharpe, gross, best-net half-life | 0.16 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.49** | -0.47 | 0.06 | 0.47 |
| unsmoothed (h0) | 0.16 | 0.49 | -0.47 | 0.06 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.35 | -0.06 | 0.07 | -0.04 | -0.66 | -0.07 | -0.50 | -0.03 | 0.38 | 0.44 | 0.50 | 0.46 | -0.29 | 0.71 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.16 | -0.23% | 0.50% | 4.0% |
| 2 | -0.09 | 0.10 | -0.28% | 0.34% | 2.7% |
| 5 | -0.13 | 0.05 | -0.40% | 0.31% | 2.4% |
| 10 | -0.16 | 0.01 | -0.50% | 0.29% | 2.3% |
| 20 | -0.18 | -0.02 | -0.59% | 0.28% | 2.2% |
| 40 | -0.21 | -0.05 | -0.66% | 0.27% | 2.1% |
| 60 | -0.21 | -0.05 | -0.66% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.27 | -0.29 | -0.30 | -0.30 | -0.31 | -0.31 | -0.32 | -0.32 | -0.32 | -0.33 | -0.35 | -0.35 | -0.36 | -0.36 | -0.37 | -0.36 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.41 | 0.04 | 0.41 | 0.04 | 0.41 | 0.04 |
| 2013 | 0.55 | 1.50 | 1.07 | 1.50 | 1.07 | 1.50 | 1.07 |
| 2014 | 0.67 | 1.99 | 1.62 | 1.99 | 1.62 | 1.99 | 1.62 |
| 2015 | -0.51 | -0.09 | -0.42 | -0.09 | -0.42 | -0.09 | -0.42 |
| 2016 | 0.70 | 2.20 | 1.88 | 2.20 | 1.88 | 2.20 | 1.88 |
| 2017 | -0.55 | -0.82 | -1.11 | -0.82 | -1.11 | -0.82 | -1.11 |
| 2018 | -0.95 | -1.24 | -1.49 | -1.24 | -1.49 | -1.24 | -1.49 |
| 2019 | -0.89 | -0.33 | -0.53 | -0.33 | -0.53 | -0.33 | -0.53 |
| 2020 | -1.45 | -1.11 | -1.27 | -1.11 | -1.27 | -1.11 | -1.27 |
| 2021 | 0.25 | 1.28 | 1.11 | 1.28 | 1.11 | 1.28 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.51% against 0.51%).
- Against the market: long side 0.74% a year (Sharpe 0.51), short side -0.22% (Sharpe -0.09; positive = its names lagged the market); long share 143%. Raw: long 8.62%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.47% | 0.46 | 0.32 |
| mid | 13% | 0.07% | 0.04 | 0.34 |
| high | -4% | -0.02% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.082% | -16.0% | 565 |
| TWP@2004-01-02 | TREX | -0.054% | -10.5% | 2471 |
| MPWR@2004-11-19 | MPWR | -0.053% | -10.3% | 2468 |
| TSLA@2010-06-29 | TSLA | -0.051% | -10.0% | 2478 |
| EXAS@2004-01-02 | EXAS | -0.051% | -10.0% | 2468 |
| DXCM@2005-04-14 | DXCM | -0.048% | -9.4% | 2479 |
| RGEN@2004-01-02 | RGEN | -0.048% | -9.4% | 1911 |
| CLVS@2011-11-16 | CLVS | 0.045% | 8.8% | 993 |
| ENPH@2012-03-30 | ENPH | -0.044% | -8.6% | 989 |
| AAON@2004-01-02 | AAON | -0.043% | -8.3% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00180 | 172.2% | -0.3101% | -6.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00195 | 151.2% | -0.2946% | -5.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00146 | 170.8% | 0.2490% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1865% | 3.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00142 | 120.1% | -0.1702% | -3.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00212 | 76.3% | -0.1617% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1594% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1532% | 3.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00172 | 86.9% | -0.1495% | -2.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00165 | 87.0% | -0.1431% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.26 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **67,153**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
