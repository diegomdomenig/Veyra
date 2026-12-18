# r2_pa26_sparse_basket_coint__d5_1530_trend

__d5_1530 on the trend-fitted basket (__trend's spread, its drift taken out).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.46 / 1.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.95 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.57 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 13.2% |
| cost-model cost a year | 4.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 1.09% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.43 |
| residual Sharpe after momentum and reversal | 1.46 | 1.42 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.51 |
| rank IC x 100 | 0.43 | 0.43 |
| IC t-stat | 4.02 | 3.86 |
| P&L t-stat, gross, unsmoothed | 3.95 | 3.73 |
| Sharpe, gross, best-net half-life | 1.18 | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.33 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.46** | 0.06 | 0.51 | 0.61 |
| unsmoothed (h0) | 1.56 | 1.46 | 0.06 | 0.51 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.33 | 0.06 | -0.13 | 0.09 | 0.22 | -0.07 | -0.61 | 0.06 | -0.30 | 0.07 | 0.17 | 0.12 | 0.09 | 0.03 | 0.48 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | 1.56 | -3.89% | 7.51% | 59.6% |
| 2 | -0.41 | 1.46 | -0.97% | 4.21% | 33.4% |
| 5 | 0.01 | 1.46 | 0.02% | 3.04% | 24.1% |
| 10 | 0.15 | 1.35 | 0.31% | 2.33% | 18.5% |
| 20 | 0.25 | 1.18 | 0.51% | 1.66% | 13.2% |
| 40 | 0.10 | 0.81 | 0.20% | 1.22% | 9.7% |
| 60 | 0.17 | 0.79 | 0.37% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.08 | 0.09 | 0.11 | 0.10 | 0.07 | 0.04 | 0.06 | 0.06 | 0.06 | 0.10 | 0.14 | 0.07 | 0.09 | 0.05 | 0.08 | 0.07 | -0.05 | -0.10 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.84 | -3.44 | 2.84 | -3.44 | 3.08 | 1.75 |
| 2013 | 0.57 | 3.16 | -4.79 | 3.16 | -4.79 | 1.09 | -0.59 |
| 2014 | 0.50 | 1.70 | -3.43 | 1.70 | -3.43 | 0.87 | -0.31 |
| 2015 | 0.65 | 2.55 | -3.28 | 2.55 | -3.28 | -0.72 | -1.95 |
| 2016 | 0.14 | 1.84 | -3.24 | 1.84 | -3.24 | 1.91 | 0.65 |
| 2017 | 0.76 | 3.34 | -4.39 | 3.34 | -4.39 | 1.52 | 0.07 |
| 2018 | 0.51 | 3.54 | -2.25 | 3.54 | -2.25 | 0.41 | -1.01 |
| 2019 | -0.18 | -0.97 | -6.43 | -0.97 | -6.43 | 0.10 | -1.18 |
| 2020 | 0.69 | 2.11 | 0.83 | 2.11 | 0.83 | 1.63 | 1.18 |
| 2021 | 0.11 | 1.16 | -1.37 | 1.16 | -1.37 | 2.27 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 3.81% against 3.87%).
- Against the market: long side 2.05% a year (Sharpe 1.39), short side 1.82% (Sharpe 1.51; positive = its names lagged the market); long share 53%. Raw: long 9.94%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.58% | 1.52 | 0.30 |
| mid | 33% | 1.27% | 1.10 | 0.34 |
| high | 27% | 1.03% | 1.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.040% | -1.0% | 1826 |
| CCL@2004-01-02 | CCL | 0.032% | 0.8% | 2202 |
| GIII@2004-01-02 | GIII | 0.032% | 0.8% | 2286 |
| PDC@2004-01-05 | PES | 0.028% | 0.7% | 815 |
| MTDR@2012-02-02 | MTDR | -0.028% | -0.7% | 1832 |
| AVII@2004-01-02 | SRPT | -0.028% | -0.7% | 2097 |
| SUPN@2012-05-01 | SUPN | 0.027% | 0.7% | 1512 |
| WYNw@2006-07-19 | TNL | 0.027% | 0.7% | 2358 |
| GLNG@2004-01-02 | GLNG | 0.027% | 0.7% | 2223 |
| AMC@2013-12-18 | AMC | -0.027% | -0.7% | 1272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2343% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1610% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1591% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00125 | 121.7% | 0.1525% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00108 | 119.6% | 0.1296% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00102 | 124.5% | 0.1266% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00126 | 99.8% | 0.1255% | 0.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1145% | 0.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00105 | 106.0% | 0.1110% | 0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00098 | 112.4% | -0.1097% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.27 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **61,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
