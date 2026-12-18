# r2_pa15_ou_expected_drift__s_hl10

Control: the s-score of __s only where the fitted half-life is at most 10 sessions (pca_s_fast's hard gate on the same residual).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.02 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.31 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.54 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.97% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.92 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.12 | 0.89 |
| residual Sharpe after momentum and reversal | 1.02 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 0.98 |
| rank IC x 100 | 0.19 | 0.16 |
| IC t-stat | 1.71 | 1.39 |
| P&L t-stat, gross, unsmoothed | 2.54 | 2.23 |
| Sharpe, gross, best-net half-life | 1.17 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.29 |
| best-net half-life | 10 | 10 |
| style R² | 0.39 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **1.02** | -0.06 | 0.36 | 0.42 |
| unsmoothed (h0) | 1.12 | 0.84 | -0.03 | 0.41 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | -0.02 | -0.10 | 0.05 | 0.28 | -0.29 | -0.39 | -0.04 | -0.29 | 0.14 | 0.24 | 0.15 | 0.16 | -0.04 | 0.39 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 1.12 | -3.29% | 5.51% | 43.8% |
| 2 | -0.06 | 1.22 | -0.13% | 2.47% | 19.6% |
| 5 | 0.21 | 1.16 | 0.42% | 1.69% | 13.4% |
| 10 | 0.39 | 1.17 | 0.75% | 1.25% | 9.9% |
| 20 | 0.25 | 0.83 | 0.47% | 0.87% | 6.9% |
| 40 | 0.17 | 0.54 | 0.36% | 0.58% | 4.6% |
| 60 | 0.02 | 0.35 | 0.04% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.22 | 0.20 | 0.22 | 0.23 | 0.20 | 0.18 | 0.14 | 0.11 | 0.09 | 0.01 | 0.02 | 0.02 | 0.03 | 0.03 | -0.00 | -0.06 | -0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.95 | 1.03 | 3.16 | -1.28 | 2.63 | 1.63 |
| 2013 | 0.08 | 0.27 | -2.13 | 0.82 | -4.00 | 0.45 | -0.88 |
| 2014 | 0.28 | 2.10 | 0.07 | 0.78 | -3.34 | 1.88 | 0.75 |
| 2015 | -0.19 | -0.35 | -2.17 | -0.64 | -4.37 | -0.68 | -1.69 |
| 2016 | 0.48 | 1.96 | 0.25 | 0.60 | -2.89 | 3.20 | 2.18 |
| 2017 | 0.22 | 0.08 | -1.97 | 0.07 | -3.94 | -0.19 | -1.38 |
| 2018 | -0.03 | 0.69 | -1.24 | 1.41 | -2.48 | -0.26 | -1.34 |
| 2019 | -0.02 | 0.35 | -1.38 | 0.25 | -3.29 | 0.80 | -0.16 |
| 2020 | 0.31 | 1.96 | 1.39 | 2.35 | 1.19 | 1.76 | 1.39 |
| 2021 | 0.21 | 2.11 | 0.94 | 1.67 | -0.69 | 2.04 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.73% against 2.59%).
- Against the market: long side 1.21% a year (Sharpe 1.01), short side 1.38% (Sharpe 1.15; positive = its names lagged the market); long share 47%. Raw: long 9.08%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.35% | 0.33 | 0.34 |
| mid | 58% | 1.50% | 1.46 | 0.33 |
| high | 29% | 0.74% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOH@2004-01-02 | MOH | 0.041% | 1.6% | 1600 |
| SNTA@2007-02-06 | MDGL | 0.034% | 1.3% | 503 |
| HRTX@2014-01-23 | HRTX | 0.033% | 1.3% | 1223 |
| GBX@2004-01-02 | GBX | 0.033% | 1.3% | 1409 |
| MTW@2004-01-02 | MTW | 0.032% | 1.2% | 1406 |
| MUR@2004-01-02 | MUR | 0.031% | 1.2% | 1406 |
| QEPw@2010-06-16 | QEP | 0.030% | 1.2% | 1259 |
| CAKE@2004-01-02 | CAKE | 0.030% | 1.2% | 1902 |
| TDSC@2004-01-02 | DDD | -0.030% | -1.1% | 1345 |
| AVII@2004-01-02 | SRPT | -0.029% | -1.1% | 1351 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00292 | 66.2% | -0.1931% | -0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00195 | 81.1% | -0.1583% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1565% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00141 | 108.0% | -0.1521% | -0.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00275 | 52.8% | -0.1453% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00152 | 95.1% | -0.1445% | -0.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00250 | 55.7% | -0.1390% | -0.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00183 | -73.9% | 0.1350% | 0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00158 | 85.3% | -0.1350% | -0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1300% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.12

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.66% against 2.48%).
- Against the market: long side 0.89% a year (Sharpe 0.69), short side 1.60% (Sharpe 1.24; positive = its names lagged the market); long share 36%. Raw: long 8.77%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.48% | 0.44 | 0.34 |
| mid | 52% | 1.29% | 1.13 | 0.33 |
| high | 28% | 0.71% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.048% | 1.9% | 1720 |
| HRTX@2014-01-23 | HRTX | 0.045% | 1.8% | 1106 |
| BLUE@2013-06-19 | BLUE | -0.037% | -1.5% | 857 |
| WOR@2004-01-02 | WOR | -0.037% | -1.5% | 1232 |
| MPET@2004-01-02 | TELL | -0.037% | -1.5% | 269 |
| TEX@2004-01-02 | TEX | 0.035% | 1.4% | 1641 |
| SNTA@2007-02-06 | MDGL | 0.034% | 1.4% | 401 |
| VNDA@2006-04-12 | VNDA | -0.033% | -1.3% | 924 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 1.3% | 548 |
| MOH@2004-01-02 | MOH | 0.033% | 1.3% | 1397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00216 | 145.0% | 0.3131% | 1.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00327 | 66.2% | -0.2163% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00174 | 121.7% | 0.2111% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00256 | 81.1% | -0.2079% | -0.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00242 | 85.3% | -0.2062% | -0.8% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00454 | -44.4% | 0.2020% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00193 | 99.8% | 0.1924% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00198 | 95.1% | -0.1885% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00160 | 108.0% | -0.1728% | -0.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00220 | 74.6% | -0.1638% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.29 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **28,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
