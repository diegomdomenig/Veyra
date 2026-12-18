# r2_ps62_weekly_lag_cont__perp_m2

__perp with M = 2 (weekly lags 5 and 10).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.56 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.15 |
| Sharpe, net, traded one session later | -1.49 |
| Sharpe, net of the cost model ($100M) | -5.29 |
| annual return, net of 5 bps | -3.67% |
| daily turnover | 31.9% |
| cost-model cost a year | 13.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.47 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.27 |
| residual Sharpe after momentum and reversal | 0.74 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.44 |
| rank IC x 100 | 0.25 | 0.20 |
| IC t-stat | 2.50 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.58 | 0.78 |
| Sharpe, gross, best-net half-life | 0.25 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.54 | -1.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.59 | **0.74** | -0.05 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.50 | 0.60 | 0.01 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.07 | -0.07 | 0.03 | 0.01 | -0.08 | -0.27 | 0.14 | -0.03 | 0.02 | 0.08 | 0.03 | 0.05 | -0.03 | 0.01 | 0.12 | -1.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.49 | 0.50 | -16.99% | 17.75% | 140.9% |
| 2 | -5.15 | 0.59 | -10.99% | 12.00% | 95.2% |
| 5 | -3.83 | 0.44 | -8.25% | 8.96% | 71.1% |
| 10 | -3.17 | 0.30 | -6.85% | 7.25% | 57.5% |
| 20 | -2.56 | 0.23 | -5.57% | 5.81% | 46.1% |
| 40 | -1.91 | 0.23 | -4.32% | 4.60% | 36.5% |
| 60 | -1.54 | 0.25 | -3.67% | 4.02% | 31.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.17 | -0.12 | -0.08 | -0.15 | 0.18 | 0.13 | -0.11 | -0.09 | -0.12 | 0.09 | 0.00 | 0.09 | 0.02 | -0.17 | -0.09 | -0.08 | 0.21 | 0.02 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.07 | 3.48 | -5.63 | 3.88 | -10.75 | 1.20 | -0.92 |
| 2013 | 0.01 | 0.47 | -9.58 | -0.13 | -17.58 | 0.30 | -2.43 |
| 2014 | 0.45 | 0.33 | -8.22 | 1.06 | -11.84 | 0.39 | -1.55 |
| 2015 | 0.09 | 1.64 | -4.04 | 0.40 | -8.56 | 1.36 | -0.82 |
| 2016 | 0.69 | 1.45 | -4.17 | 2.37 | -6.65 | 0.16 | -1.98 |
| 2017 | -0.02 | -0.38 | -8.76 | 0.65 | -11.58 | -1.30 | -3.56 |
| 2018 | 0.06 | 0.10 | -7.24 | 0.43 | -10.80 | 0.36 | -1.74 |
| 2019 | 0.25 | 0.80 | -6.11 | 0.60 | -10.37 | -0.43 | -1.77 |
| 2020 | -0.26 | 0.21 | -2.96 | -1.07 | -5.86 | 1.30 | 0.01 |
| 2021 | 0.13 | -0.61 | -5.22 | -0.04 | -7.63 | -0.83 | -2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.59

- Top 1% of name-days: 38% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.17% against 1.26%).
- Against the market: long side 0.67% a year (Sharpe 0.58), short side 0.59% (Sharpe 0.52; positive = its names lagged the market); long share 53%. Raw: long 8.54%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.91% | 0.90 | 0.34 |
| mid | 19% | 0.24% | 0.22 | 0.34 |
| high | 8% | 0.10% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.050% | 4.0% | 1595 |
| ICPT@2012-10-11 | ICPT | 0.047% | 3.7% | 2014 |
| GME@2004-01-02 | GME | -0.045% | -3.6% | 2285 |
| WTW@2004-01-02 | WW | -0.043% | -3.4% | 2411 |
| PTCT@2013-06-20 | PTCT | 0.032% | 2.5% | 1826 |
| OMER@2009-10-08 | OMER | -0.030% | -2.4% | 1742 |
| MU@2004-01-02 | MU | -0.028% | -2.2% | 2517 |
| KORS@2011-12-15 | CPRI | -0.028% | -2.2% | 2286 |
| REGI@2012-01-19 | REGI | 0.027% | 2.2% | 2098 |
| LACO@2004-01-02 | GDEN | 0.026% | 2.1% | 583 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00282 | 110.5% | 0.3121% | 2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00105 | 281.1% | 0.2941% | 2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00251 | 103.9% | -0.2610% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00134 | 193.5% | 0.2597% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00156 | 134.8% | -0.2105% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00197 | -92.8% | -0.1828% | -1.5% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00193 | -91.8% | -0.1771% | -1.4% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00150 | 112.4% | 0.1684% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00130 | 121.7% | 0.1586% | 1.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00185 | 83.0% | -0.1537% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.96% against 1.01%).
- Against the market: long side 0.62% a year (Sharpe 0.57), short side 0.40% (Sharpe 0.37; positive = its names lagged the market); long share 61%. Raw: long 8.49%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.62% | 0.61 | 0.34 |
| mid | 25% | 0.25% | 0.25 | 0.34 |
| high | 14% | 0.14% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.046% | 4.6% | 1595 |
| GES@2004-01-02 | GES | -0.032% | -3.2% | 2517 |
| SNCR@2006-06-15 | SNCR | 0.030% | 3.0% | 1607 |
| WTW@2004-01-02 | WW | -0.030% | -2.9% | 2411 |
| ICPT@2012-10-11 | ICPT | 0.028% | 2.8% | 2014 |
| PTCT@2013-06-20 | PTCT | 0.028% | 2.8% | 1826 |
| ZGNX@2010-11-23 | ZGNX | 0.027% | 2.6% | 1574 |
| REGI@2012-01-19 | REGI | 0.026% | 2.6% | 2098 |
| WKHS@2016-01-07 | WKHS | 0.026% | 2.6% | 379 |
| PVAC@2016-12-28 | PVAC | 0.026% | 2.6% | 440 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2214% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2092% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00139 | 134.8% | -0.1875% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00060 | 281.1% | 0.1686% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1491% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1439% | 1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00108 | 110.5% | 0.1199% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00127 | -92.8% | -0.1180% | -1.2% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1123% | -1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00133 | -84.5% | -0.1121% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.26 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **72,921**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
