# r2_ea4_rev_surp_z__growth_o63vs

EA4 __own63_vs on fast growers only (year-on-year revenue growth at least 15%).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.80 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.90 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 18% / 24% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.85 |
| IC t-stat (Newey-West, 10 lags) | 4.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.93% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.92 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.82 | 0.82 |
| residual Sharpe after momentum and reversal | 0.80 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.94 |
| rank IC x 100 | 0.31 | 0.33 |
| IC t-stat | 4.95 | 5.08 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.38 |
| Sharpe, gross, best-net half-life | 0.88 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.80** | 0.20 | -0.01 | 0.24 |
| unsmoothed (h0) | 0.82 | 0.74 | 0.16 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.10 | 0.09 | -0.11 | 0.08 | 0.44 | 0.03 | 0.25 | 0.13 | -0.26 | -0.21 | -0.19 | -0.16 | 0.19 | 0.26 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.82 | 0.58% | 0.84% | 6.7% |
| 2 | 0.35 | 0.77 | 0.66% | 0.60% | 4.8% |
| 5 | 0.43 | 0.81 | 0.83% | 0.52% | 4.1% |
| 10 | 0.48 | 0.83 | 0.95% | 0.47% | 3.8% |
| 20 | 0.51 | 0.84 | 1.00% | 0.43% | 3.4% |
| 40 | 0.56 | 0.87 | 1.06% | 0.38% | 3.0% |
| 60 | 0.57 | 0.88 | 1.06% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.30 | 0.29 | 0.27 | 0.28 | 0.30 | 0.30 | 0.30 | 0.29 | 0.28 | 0.27 | 0.29 | 0.28 | 0.28 | 0.27 | 0.29 | 0.29 | 0.30 | 0.28 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.46 | -0.47 | -0.70 | -0.25 | -0.66 | -0.47 | -0.70 |
| 2014 | 0.17 | 2.42 | 2.03 | 1.22 | 0.50 | 2.42 | 2.03 |
| 2015 | 0.21 | 0.60 | 0.26 | 1.10 | 0.52 | 0.60 | 0.26 |
| 2016 | 0.19 | -0.61 | -0.92 | -0.74 | -1.27 | -0.61 | -0.92 |
| 2017 | 0.30 | 2.47 | 2.06 | 1.54 | 0.82 | 2.47 | 2.06 |
| 2018 | 0.43 | 1.42 | 1.05 | 2.11 | 1.41 | 1.42 | 1.05 |
| 2019 | -0.00 | -0.04 | -0.36 | -0.37 | -0.87 | -0.04 | -0.36 |
| 2020 | 0.26 | 1.03 | 0.76 | 1.38 | 0.94 | 1.03 | 0.76 |
| 2021 | 0.87 | 2.54 | 2.14 | 2.69 | 2.02 | 2.54 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: -1% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.64% against 1.63%).
- Against the market: long side 1.93% a year (Sharpe 0.73), short side -0.33% (Sharpe -0.17; positive = its names lagged the market); long share 121%. Raw: long 7.88%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.39% | 0.36 | 0.24 |
| mid | 28% | 0.46% | 0.41 | 0.29 |
| high | 48% | 0.79% | 0.74 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HUBS@2014-10-09 | HUBS | 0.122% | 7.5% | 1483 |
| FIVN@2014-04-04 | FIVN | 0.103% | 6.3% | 1300 |
| SHOP@2015-05-21 | SHOP | 0.100% | 6.1% | 1176 |
| VEEV@2013-10-16 | VEEV | 0.098% | 6.0% | 1786 |
| INCY@2004-01-02 | INCY | -0.086% | -5.3% | 2120 |
| TSLA@2010-06-29 | TSLA | -0.067% | -4.1% | 2063 |
| SIVB@2004-01-02 | SIVB | 0.065% | 4.0% | 2060 |
| ARES@2014-05-02 | ARES | -0.065% | -3.9% | 726 |
| TWST@2018-10-31 | TWST | 0.062% | 3.8% | 464 |
| Z@2011-07-20 | Z | 0.060% | 3.7% | 2116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | GOOG@2004-08-19 | GOOG | -0.02793 | 13.8% | -0.3854% | -2.4% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01121 | 33.5% | -0.3753% | -2.3% |  |
| 2013-07-31 | V@2008-03-19 | V | 0.04301 | -7.5% | -0.3242% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00181 | 170.8% | 0.3083% | 1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00248 | 120.1% | -0.2980% | -1.8% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00412 | 65.4% | 0.2692% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00149 | 168.1% | -0.2504% | -1.5% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00518 | -43.6% | -0.2262% | -1.4% |  |
| 2015-11-06 | ECOM@2013-05-23 | ECOM | 0.00474 | 45.0% | 0.2131% | 1.3% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.00723 | 29.2% | 0.2111% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: -35% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.68% against 1.63%).
- Against the market: long side 2.02% a year (Sharpe 0.68), short side -0.40% (Sharpe -0.16; positive = its names lagged the market); long share 125%. Raw: long 7.97%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.71% | 0.63 | 0.24 |
| mid | 22% | 0.36% | 0.29 | 0.30 |
| high | 34% | 0.56% | 0.47 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INCY@2004-01-02 | INCY | -0.091% | -5.6% | 1381 |
| HUBS@2014-10-09 | HUBS | 0.090% | 5.5% | 1448 |
| SHOP@2015-05-21 | SHOP | 0.085% | 5.2% | 1129 |
| VEEV@2013-10-16 | VEEV | 0.082% | 5.0% | 1752 |
| FIVN@2014-04-04 | FIVN | 0.079% | 4.8% | 1102 |
| ROKU@2017-09-28 | ROKU | 0.078% | 4.8% | 706 |
| LGND@2004-01-02 | LGND | -0.069% | -4.2% | 1387 |
| Z@2011-07-20 | Z | 0.066% | 4.1% | 1827 |
| SIVB@2004-01-02 | SIVB | 0.061% | 3.8% | 1297 |
| TWLO@2016-06-23 | TWLO | -0.061% | -3.7% | 1080 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00415 | 120.1% | -0.4982% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00308 | 130.4% | 0.4011% | 2.5% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | -0.01137 | 33.5% | -0.3808% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00219 | 170.8% | -0.3740% | -2.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00404 | -81.4% | 0.3291% | 2.0% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3078% | 1.9% |  |
| 2013-07-31 | V@2008-03-19 | V | 0.03555 | -7.5% | -0.2680% | -1.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00397 | 65.4% | 0.2594% | 1.6% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | 0.00417 | -60.5% | -0.2526% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00188 | 130.0% | -0.2445% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.30 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **31,572**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
