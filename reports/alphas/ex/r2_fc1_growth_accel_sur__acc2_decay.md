# r2_fc1_growth_accel_sur__acc2_decay

__acc2 decayed linearly to 0 over 60 sessions from the release.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.00 |
| IC t-stat (Newey-West, 10 lags) | 6.18 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0049 / 6.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.54 |
| residual Sharpe after momentum and reversal | 0.80 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.59 |
| rank IC x 100 | 0.49 | 0.53 |
| IC t-stat | 6.18 | 5.46 |
| P&L t-stat, gross, unsmoothed | 2.68 | 1.79 |
| Sharpe, gross, best-net half-life | 0.77 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.41 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.80** | 0.21 | -0.03 | 0.32 |
| unsmoothed (h0) | 0.81 | 0.80 | 0.21 | -0.03 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.14 | 0.02 | -0.03 | 0.01 | -0.07 | 0.57 | 0.02 | 0.08 | 0.19 | -0.20 | -0.21 | -0.10 | -0.06 | 0.16 | 0.41 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.81 | 0.09% | 1.01% | 8.0% |
| 2 | 0.11 | 0.69 | 0.19% | 0.72% | 5.7% |
| 5 | 0.18 | 0.65 | 0.31% | 0.56% | 4.4% |
| 10 | 0.29 | 0.68 | 0.51% | 0.44% | 3.5% |
| 20 | 0.40 | 0.76 | 0.73% | 0.39% | 3.1% |
| 40 | 0.45 | 0.77 | 0.84% | 0.36% | 2.9% |
| 60 | 0.44 | 0.75 | 0.86% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.47 | 0.46 | 0.47 | 0.49 | 0.49 | 0.50 | 0.48 | 0.46 | 0.46 | 0.45 | 0.43 | 0.43 | 0.43 | 0.42 | 0.42 | 0.43 | 0.44 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 2.94 | 1.87 | 2.94 | 1.87 | 2.88 | 2.46 |
| 2013 | 0.49 | 0.90 | -0.38 | 0.90 | -0.38 | 0.76 | 0.28 |
| 2014 | 0.63 | 1.94 | 0.77 | 1.94 | 0.77 | 2.56 | 2.06 |
| 2015 | 0.72 | 1.10 | 0.23 | 1.10 | 0.23 | 1.38 | 1.07 |
| 2016 | 0.31 | -0.46 | -1.48 | -0.46 | -1.48 | -0.17 | -0.54 |
| 2017 | 0.35 | 2.07 | 1.13 | 2.07 | 1.13 | 1.75 | 1.37 |
| 2018 | 0.27 | 0.60 | -0.43 | 0.60 | -0.43 | -1.39 | -1.84 |
| 2019 | 0.40 | 0.31 | -0.56 | 0.31 | -0.56 | 0.14 | -0.19 |
| 2020 | 0.60 | 0.19 | -0.20 | 0.19 | -0.20 | -0.05 | -0.25 |
| 2021 | 0.47 | 0.95 | 0.19 | 0.95 | 0.19 | 1.45 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -38% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.40% against 1.36%).
- Against the market: long side 1.02% a year (Sharpe 0.80), short side 0.33% (Sharpe 0.29; positive = its names lagged the market); long share 75%. Raw: long 8.89%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.45% | 0.52 | 0.34 |
| mid | 35% | 0.48% | 0.56 | 0.34 |
| high | 32% | 0.43% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CEMP@2012-02-03 | CEMP | -0.049% | -3.6% | 434 |
| SRNE@2013-10-25 | SRNE | 0.041% | 3.1% | 800 |
| NVAX@2004-01-02 | NVAX | 0.041% | 3.0% | 882 |
| NLNK@2011-11-11 | NLNK | 0.040% | 2.9% | 716 |
| PTCT@2013-06-20 | PTCT | -0.037% | -2.8% | 1631 |
| IMMU@2004-01-02 |  | 0.037% | 2.7% | 859 |
| EXAS@2004-01-02 | EXAS | -0.035% | -2.6% | 1873 |
| UNFI@2004-01-02 | UNFI | -0.034% | -2.5% | 2338 |
| OSTK@2004-01-02 | OSTK | 0.034% | 2.5% | 1935 |
| ZONA@2004-01-02 | RPRX | 0.034% | 2.5% | 595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 230.9% | 0.2962% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00141 | 172.2% | 0.2431% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00174 | 130.4% | 0.2273% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00127 | 170.8% | 0.2161% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00136 | 151.2% | 0.2054% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00188 | 98.0% | 0.1840% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00104 | 168.1% | -0.1753% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00133 | 130.0% | -0.1729% | -1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1549% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00134 | 112.2% | -0.1507% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.53 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **12,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
