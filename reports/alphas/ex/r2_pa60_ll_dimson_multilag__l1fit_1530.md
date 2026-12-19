# r2_pa60_ll_dimson_multilag__l1fit_1530

The 15:30 lag-1 term (industry + cluster) with b_1 from a fit on the same-day and lag-1 aggregate only (no lags 2-4).

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 13% / 12% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.38 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 4.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.84 |
| Sharpe, net, traded one session later | -1.70 |
| Sharpe, net of the cost model ($100M) | -4.46 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 17.2% |
| cost-model cost a year | 6.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 1.07 |
| residual Sharpe after momentum and reversal | 1.06 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 1.12 |
| rank IC x 100 | 0.23 | 0.28 |
| IC t-stat | 4.38 | 4.58 |
| P&L t-stat, gross, unsmoothed | 3.73 | 3.53 |
| Sharpe, gross, best-net half-life | 0.18 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.44 | -1.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.06** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.10 | 1.06 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.01 | 0.03 | 0.00 | -0.00 | 0.21 | 0.11 | 0.06 | 0.08 | -0.13 | -0.11 | -0.08 | -0.05 | 0.05 | 0.07 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.84 | 1.10 | -15.46% | 16.52% | 131.1% |
| 2 | -6.81 | 0.99 | -8.98% | 10.03% | 79.6% |
| 5 | -4.50 | 0.81 | -5.95% | 6.77% | 53.8% |
| 10 | -3.23 | 0.67 | -4.27% | 4.90% | 38.9% |
| 20 | -2.29 | 0.48 | -3.10% | 3.50% | 27.8% |
| 40 | -1.71 | 0.26 | -2.44% | 2.55% | 20.3% |
| 60 | -1.44 | 0.18 | -2.16% | 2.17% | 17.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.10 | -0.01 | -0.01 | 0.01 | -0.07 | -0.00 | 0.02 | 0.04 | 0.01 | -0.01 | 0.08 | -0.01 | -0.07 | 0.03 | 0.11 | 0.12 | 0.05 | -0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.99 | -15.99 | 1.99 | -15.99 | 0.13 | -1.69 |
| 2013 | 0.23 | 1.47 | -18.54 | 1.47 | -18.54 | 0.83 | -1.41 |
| 2014 | 0.36 | 0.79 | -15.93 | 0.79 | -15.93 | -1.16 | -2.92 |
| 2015 | 0.12 | 1.79 | -12.26 | 1.79 | -12.26 | 0.54 | -0.79 |
| 2016 | 0.17 | 0.84 | -12.63 | 0.84 | -12.63 | -0.77 | -2.56 |
| 2017 | 0.36 | 0.95 | -15.31 | 0.95 | -15.31 | -0.12 | -1.83 |
| 2018 | 0.26 | 1.82 | -14.38 | 1.82 | -14.38 | 0.75 | -1.10 |
| 2019 | 0.01 | 0.38 | -13.83 | 0.38 | -13.83 | 1.36 | -0.36 |
| 2020 | 0.26 | 1.19 | -7.44 | 1.19 | -7.44 | -0.07 | -1.19 |
| 2021 | 0.17 | 0.39 | -13.14 | 0.39 | -13.14 | 0.45 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 41% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 1.30% against 1.31%).
- Against the market: long side 0.97% a year (Sharpe 1.10), short side 0.34% (Sharpe 0.39; positive = its names lagged the market); long share 74%. Raw: long 8.85%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.82% | 0.99 | 0.33 |
| mid | 21% | 0.28% | 0.35 | 0.32 |
| high | 16% | 0.21% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.045% | 3.4% | 1251 |
| RDFN@2017-07-28 | RDFN | 0.039% | 3.0% | 687 |
| ARVN@2018-09-27 | ARVN | 0.035% | 2.7% | 349 |
| PTEN@2004-01-02 | PTEN | -0.034% | -2.6% | 2075 |
| ERI@2014-09-22 | CZR | 0.034% | 2.6% | 1044 |
| SNHY@2004-01-02 | HLIO | 0.033% | 2.5% | 2475 |
| HZNP@2011-07-28 | HZNP | 0.032% | 2.5% | 1838 |
| PLAY@2014-10-10 | PLAY | -0.032% | -2.5% | 1444 |
| PRIM@2008-08-04 | PRIM | 0.030% | 2.3% | 1609 |
| REGI@2012-01-19 | REGI | -0.029% | -2.2% | 1969 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00166 | 168.1% | -0.2787% | -2.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00198 | 95.1% | 0.1883% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00157 | 114.4% | 0.1800% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00097 | 170.8% | -0.1653% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00193 | -84.5% | -0.1631% | -1.2% | yes |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00228 | -61.3% | -0.1399% | -1.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00215 | 64.9% | -0.1393% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00113 | 119.6% | 0.1346% | 1.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00152 | 86.9% | -0.1321% | -1.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00269 | 46.3% | 0.1245% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.22 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **90,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
