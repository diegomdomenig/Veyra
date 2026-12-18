# r2_pa26_sparse_basket_coint__d5_1530_p1

Control (one partner, every stock): the 5-session change with the partial day of the pair spread against the most correlated name.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.43 / 1.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 13.6% |
| cost-model cost a year | 4.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.57% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.20 |
| residual Sharpe after momentum and reversal | 1.23 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.43 | 1.26 |
| rank IC x 100 | 0.25 | 0.23 |
| IC t-stat | 2.30 | 1.99 |
| P&L t-stat, gross, unsmoothed | 3.30 | 3.00 |
| Sharpe, gross, best-net half-life | 0.73 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.23** | -0.01 | 0.49 | 0.63 |
| unsmoothed (h0) | 1.36 | 1.23 | -0.01 | 0.49 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | -0.00 | -0.11 | 0.05 | 0.21 | -0.45 | -0.47 | -0.12 | -0.35 | 0.22 | 0.31 | 0.20 | 0.23 | -0.09 | 0.58 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 1.36 | -4.61% | 7.47% | 59.3% |
| 2 | -0.74 | 1.29 | -1.64% | 4.23% | 33.6% |
| 5 | -0.31 | 1.20 | -0.68% | 3.04% | 24.2% |
| 10 | -0.11 | 1.03 | -0.24% | 2.30% | 18.2% |
| 20 | -0.08 | 0.73 | -0.20% | 1.71% | 13.6% |
| 40 | -0.15 | 0.43 | -0.40% | 1.29% | 10.3% |
| 60 | -0.22 | 0.27 | -0.61% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.05 | 0.01 | 0.03 | -0.00 | -0.03 | -0.04 | -0.02 | -0.00 | 0.02 | 0.01 | -0.02 | -0.03 | -0.05 | -0.08 | -0.02 | -0.03 | -0.15 | -0.21 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.72 | -3.51 | 2.72 | -3.51 | 2.30 | 1.30 |
| 2013 | 0.20 | 1.54 | -5.83 | 1.54 | -5.83 | 0.58 | -0.89 |
| 2014 | 0.28 | 1.31 | -4.17 | 1.31 | -4.17 | -0.32 | -1.35 |
| 2015 | 0.34 | 1.49 | -4.48 | 1.49 | -4.48 | -0.75 | -1.74 |
| 2016 | 0.19 | 1.80 | -3.56 | 1.80 | -3.56 | 2.14 | 1.04 |
| 2017 | 0.47 | 2.21 | -4.74 | 2.21 | -4.74 | 0.58 | -0.73 |
| 2018 | 0.39 | 3.62 | -2.38 | 3.62 | -2.38 | -0.07 | -1.26 |
| 2019 | -0.26 | -0.61 | -6.35 | -0.61 | -6.35 | 0.81 | -0.25 |
| 2020 | 0.62 | 2.11 | 0.69 | 2.11 | 0.69 | 1.09 | 0.70 |
| 2021 | -0.10 | 0.64 | -2.10 | 0.64 | -2.10 | 1.07 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.43 (return a year 3.10% against 3.11%).
- Against the market: long side 1.52% a year (Sharpe 1.15), short side 1.59% (Sharpe 1.42; positive = its names lagged the market); long share 49%. Raw: long 9.41%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.25% | 1.25 | 0.32 |
| mid | 39% | 1.21% | 1.29 | 0.34 |
| high | 21% | 0.64% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.3% | 2279 |
| CWEI@2004-01-02 |  | -0.039% | -1.2% | 1336 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.0% | 2005 |
| KEY@2004-01-02 | KEY | 0.030% | 0.9% | 2517 |
| BLMN@2012-08-08 | BLMN | 0.028% | 0.9% | 2102 |
| RAD@2004-01-02 | RAD | -0.027% | -0.9% | 1442 |
| BCEI@2011-12-15 |  | -0.027% | -0.9% | 1547 |
| GMCR@2004-01-02 | GMCR | -0.025% | -0.8% | 984 |
| GCA@2005-09-23 | EVRI | 0.024% | 0.8% | 1045 |
| MTW@2004-01-02 | MTW | 0.024% | 0.8% | 2408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2068% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1992% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1404% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00104 | 121.7% | 0.1260% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00084 | 146.0% | 0.1227% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1218% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1210% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00067 | 171.6% | 0.1155% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1083% | 0.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00099 | 108.0% | 0.1065% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.16 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **60,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
