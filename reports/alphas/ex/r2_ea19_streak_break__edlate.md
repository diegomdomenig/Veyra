# r2_ea19_streak_break__edlate

EA19 DIAGNOSTIC (decision 2, not tradable): the catalogue form on records last edited more than two years after the release.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.20 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.22 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 46% / 72% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 0.9% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.12 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.03 | -0.04 |
| residual Sharpe after momentum and reversal | 0.20 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.13 |
| rank IC x 100 | 0.02 | -0.36 |
| IC t-stat | 0.04 | -0.77 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.12 |
| Sharpe, gross, best-net half-life | 0.20 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.00 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.20 | **0.20** | -0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.03 | 0.03 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.01 | 0.01 | -0.03 | 0.03 | -0.01 | -0.01 | -0.04 | 0.01 | 0.03 | 0.03 | 0.02 | 0.01 | -0.02 | 0.00 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.03 | -0.13% | 0.13% | 1.0% |
| 2 | -0.01 | 0.20 | -0.01% | 0.11% | 0.9% |
| 5 | -0.12 | 0.07 | -0.09% | 0.11% | 0.9% |
| 10 | -0.55 | -0.39 | -0.47% | 0.10% | 0.8% |
| 20 | -0.61 | -0.48 | -0.58% | 0.08% | 0.7% |
| 40 | -0.51 | -0.38 | -0.52% | 0.08% | 0.7% |
| 60 | -0.73 | -0.60 | -0.80% | 0.09% | 0.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.03 | 0.18 | 0.44 | 0.36 | 0.42 | 0.26 | 0.28 | 0.10 | 0.14 | 0.26 | 0.69 | 0.66 | 0.51 | 0.52 | 0.59 | 0.50 | 0.46 | 0.28 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -1.08 | 0.16 | -0.10 | 0.63 | 0.29 | 0.16 | -0.10 |
| 2014 | 0.56 | 0.32 | -0.27 | -0.59 | -1.29 | 0.32 | -0.27 |
| 2015 | nan | -0.75 | -0.97 | n/a | n/a | -0.75 | -0.97 |
| 2016 | -2.86 | 1.73 | 1.51 | 1.37 | 0.52 | 1.73 | 1.51 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.20

- Top 1% of name-days: 19% of the gross P&L (46% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.14% against 0.13%).
- Against the market: long side 0.10% a year (Sharpe 0.20), short side 0.03% (Sharpe 0.05; positive = its names lagged the market); long share 76%. Raw: long 0.64%, short -0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.03% | 0.10 | 0.02 |
| mid | 43% | 0.06% | 0.12 | 0.03 |
| high | 33% | 0.04% | 0.09 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDAY@2012-10-12 | WDAY | 0.059% | 46.0% | 204 |
| SZI@2004-05-12 | XPO | 0.058% | 45.1% | 235 |
| INCY@2004-01-02 | INCY | -0.058% | -44.8% | 235 |
| FET@2012-04-12 | FET | -0.054% | -41.7% | 235 |
| NBR@2004-01-02 | NBR | 0.053% | 41.3% | 235 |
| RMTI@2004-01-02 | RMTI | -0.036% | -28.0% | 204 |
| HLF@2004-12-16 | HLF | 0.036% | 27.6% | 235 |
| AGO@2004-04-23 | AGO | 0.035% | 27.1% | 235 |
| VNTV@2012-03-22 | VNTV | -0.030% | -23.7% | 235 |
| FTK@2005-07-27 | FTK | 0.029% | 22.9% | 235 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.02088 | 33.5% | -0.6992% | -54.5% |  |
| 2013-12-02 | IR@2004-01-02 | IR | -0.01481 | -22.2% | 0.3288% | 25.6% |  |
| 2014-12-19 | NBR@2004-01-02 | NBR | -0.01851 | 14.6% | -0.2709% | -21.1% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.01815 | -14.3% | 0.2602% | 20.3% |  |
| 2014-04-01 | RBCN@2007-11-16 | RBCN | 0.01655 | 15.0% | 0.2478% | 19.3% |  |
| 2014-11-28 | NBR@2004-01-02 | NBR | -0.01765 | -12.9% | 0.2284% | 17.8% |  |
| 2013-09-05 | LPX@2004-01-02 | LPX | 0.01872 | 11.1% | 0.2073% | 16.2% |  |
| 2013-09-24 | AMAT@2004-01-02 | AMAT | -0.02234 | 9.1% | -0.2032% | -15.8% |  |
| 2013-08-13 | MU@2004-01-02 | MU | 0.02322 | 8.2% | 0.1914% | 14.9% |  |
| 2014-02-24 | HUM@2004-01-02 | HUM | -0.01724 | 10.6% | -0.1822% | -14.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -475% of the gross P&L (46% of the absolute contributions); top 10 names: -597%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.03% against 0.02%).
- Against the market: long side 0.01% a year (Sharpe 0.02), short side 0.00% (Sharpe 0.01; positive = its names lagged the market); long share 73%. Raw: long 0.93%, short -0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -174% | -0.03% | -0.10 | 0.02 |
| mid | 473% | 0.08% | 0.19 | 0.03 |
| high | -199% | -0.04% | -0.08 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WDAY@2012-10-12 | WDAY | 0.060% | 336.8% | 180 |
| INCY@2004-01-02 | INCY | -0.052% | -295.6% | 207 |
| NBR@2004-01-02 | NBR | 0.045% | 253.2% | 207 |
| SZI@2004-05-12 | XPO | 0.043% | 244.5% | 207 |
| FET@2012-04-12 | FET | -0.041% | -234.5% | 207 |
| SWKS@2004-01-02 | SWKS | -0.037% | -211.5% | 207 |
| YHOO@2004-01-02 | YHOO | -0.031% | -176.7% | 207 |
| TPX@2004-01-02 | TPX | -0.031% | -173.9% | 207 |
| RMTI@2004-01-02 | RMTI | -0.031% | -172.7% | 180 |
| VNTV@2012-03-22 | VNTV | -0.030% | -167.1% | 207 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.02006 | 33.5% | -0.6716% | -380.4% |  |
| 2013-12-02 | IR@2004-01-02 | IR | -0.01486 | -22.2% | 0.3300% | 186.9% |  |
| 2014-12-19 | NBR@2004-01-02 | NBR | -0.01811 | 14.6% | -0.2650% | -150.1% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.01794 | -14.3% | 0.2572% | 145.7% |  |
| 2014-04-01 | RBCN@2007-11-16 | RBCN | 0.01717 | 15.0% | 0.2570% | 145.6% |  |
| 2014-11-28 | NBR@2004-01-02 | NBR | -0.01739 | -12.9% | 0.2251% | 127.5% |  |
| 2013-09-05 | LPX@2004-01-02 | LPX | 0.01893 | 11.1% | 0.2096% | 118.8% |  |
| 2013-08-13 | MU@2004-01-02 | MU | 0.02322 | 8.2% | 0.1914% | 108.4% |  |
| 2014-12-17 | NBR@2004-01-02 | NBR | -0.01896 | 9.3% | -0.1768% | -100.2% |  |
| 2014-02-24 | HUM@2004-01-02 | HUM | -0.01649 | 10.6% | -0.1744% | -98.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.13 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **49,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
