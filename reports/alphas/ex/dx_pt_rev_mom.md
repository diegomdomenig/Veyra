# dx_pt_rev_mom

Price-target revision momentum: mean log(new / old target) over target changes in the last w sessions minus the stock's own w-session log return (0 without changes) [w=21, rank].

Family D, catalogue idea AN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.90 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.89 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 44% / 44% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.61 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0125 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 3.00% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.90% / 1.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.92 | **0.90** | 0.17 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.81 | 0.74 | 0.13 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.03 | -0.04 | 0.05 | -0.01 | 0.16 | 0.05 | 0.03 | 0.06 | -0.06 | -0.07 | -0.04 | -0.06 | 0.03 | 0.04 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.81 | 1.07% | 4.29% | 34.1% |
| 2 | 0.17 | 0.58 | 1.02% | 2.34% | 18.5% |
| 5 | 0.44 | 0.76 | 2.46% | 1.59% | 12.6% |
| 10 | 0.63 | 0.90 | 3.20% | 1.15% | 9.1% |
| 20 | 0.68 | 0.92 | 3.00% | 0.82% | 6.5% |
| 40 | 0.61 | 0.83 | 2.28% | 0.59% | 4.7% |
| 60 | 0.57 | 0.79 | 1.96% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.35 | -0.41 | -0.31 | -0.54 | -0.38 | -0.34 | -0.41 | -0.42 | -0.49 | -0.44 | -0.38 | -0.51 | -0.51 | -0.42 | -0.48 | -0.51 | -0.20 | -0.22 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.18 | -0.78 | 0.24 | -1.79 | -0.18 | -0.78 |
| 2013 | 0.72 | 0.37 | 0.12 | 0.99 | 0.32 | 0.37 | 0.12 |
| 2014 | 0.17 | -0.15 | -0.42 | 0.30 | -0.56 | -0.15 | -0.42 |
| 2015 | -0.30 | 1.64 | 1.41 | 0.62 | 0.04 | 1.64 | 1.41 |
| 2016 | -0.71 | 1.58 | 1.29 | 1.70 | 0.98 | 1.58 | 1.29 |
| 2017 | -1.33 | 1.30 | 1.01 | 1.16 | 0.42 | 1.30 | 1.01 |
| 2018 | -0.40 | 0.23 | -0.09 | 0.38 | -0.57 | 0.23 | -0.09 |
| 2019 | -0.25 | -0.46 | -0.77 | -0.70 | -1.38 | -0.46 | -0.77 |
| 2020 | -1.64 | 1.38 | 1.19 | 0.36 | -0.26 | 1.38 | 1.19 |
| 2021 | 0.52 | 1.87 | 1.71 | 2.04 | 1.64 | 1.87 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.92

- Top 1% of name-days: 144% of the gross P&L (44% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.83% against 4.06%).
- Against the market: long side 2.90% a year (Sharpe 0.69), short side 1.14% (Sharpe 0.31; positive = its names lagged the market); long share 72%. Raw: long 10.78%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.53% | 0.39 | 0.18 |
| mid | 19% | 0.77% | 0.33 | 0.25 |
| high | 68% | 2.76% | 0.71 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.437% | 10.8% | 2517 |
| ZM@2019-04-18 | ZM | 0.363% | 8.9% | 442 |
| SHOP@2015-05-21 | SHOP | 0.304% | 7.5% | 1407 |
| ESPR@2013-06-26 | ESPR | 0.271% | 6.7% | 1762 |
| MRNA@2018-12-07 | MRNA | -0.247% | -6.1% | 525 |
| ARCT@2017-11-16 | ARCT | 0.237% | 5.8% | 357 |
| BLUE@2013-06-19 | BLUE | 0.220% | 5.4% | 1868 |
| UNXLD@2010-12-10 | UNXL | -0.206% | -5.1% | 423 |
| SQ@2015-11-19 | SQ | 0.206% | 5.1% | 1279 |
| AVII@2004-01-02 | SRPT | 0.202% | 5.0% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | 0.04945 | 40.8% | 2.0168% | 5.0% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.04530 | 42.9% | 1.9444% | 4.8% |  |
| 2021-06-22 | TDSC@2004-01-02 | DDD | -0.05454 | 27.7% | -1.5088% | -3.7% |  |
| 2013-09-13 | AVN@2004-01-02 | AVNR | 0.07548 | -18.2% | -1.3764% | -3.4% |  |
| 2015-03-17 | ESPR@2013-06-26 | ESPR | 0.04558 | 29.2% | 1.3301% | 3.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.02223 | -57.4% | 1.2762% | 3.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.01608 | 70.5% | -1.1344% | -2.8% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | 0.02655 | 41.0% | 1.0881% | 2.7% |  |
| 2021-07-20 | AMC@2013-12-18 | AMC | -0.04430 | 24.5% | -1.0838% | -2.7% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.02222 | 46.6% | -1.0363% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 132% of the gross P&L (52% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 5.14% against 5.61%).
- Against the market: long side 5.03% a year (Sharpe 0.82), short side 0.58% (Sharpe 0.12; positive = its names lagged the market); long share 90%. Raw: long 12.78%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.70% | 0.32 | 0.19 |
| mid | 30% | 1.68% | 0.40 | 0.25 |
| high | 58% | 3.23% | 0.58 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | 1.127% | 20.1% | 283 |
| MRNA@2018-12-07 | MRNA | -0.696% | -12.4% | 515 |
| SHOP@2015-05-21 | SHOP | 0.594% | 10.6% | 1397 |
| OCN@2004-01-02 | OCN | -0.571% | -10.2% | 1125 |
| NCLH@2013-01-18 | NCLH | -0.522% | -9.3% | 2004 |
| PCG@2004-01-02 | PCG | 0.469% | 8.4% | 2507 |
| WFR@2004-01-02 | SUNE | 0.465% | 8.3% | 671 |
| TSLA@2010-06-29 | TSLA | 0.401% | 7.2% | 2507 |
| AVII@2004-01-02 | SRPT | 0.369% | 6.6% | 2317 |
| PLUG@2004-01-02 | PLUG | 0.341% | 6.1% | 432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-28 | BBIO@2019-06-27 | BBIO | 0.38213 | 18.0% | 6.8838% | 12.3% |  |
| 2021-12-31 | BBIO@2019-06-27 | BBIO | 0.24406 | 14.6% | 3.5729% | 6.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.04599 | 73.9% | 3.3965% | 6.1% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.08063 | -36.2% | -2.9169% | -5.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.04982 | -57.4% | 2.8599% | 5.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.03741 | 70.5% | -2.6390% | -4.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.03357 | 74.6% | 2.5039% | 4.5% |  |
| 2020-11-30 | MRNA@2018-12-07 | MRNA | -0.11441 | 20.2% | -2.3156% | -4.1% |  |
| 2020-08-27 | FLGT@2016-09-29 | FLGT | 0.07330 | -28.1% | -2.0583% | -3.7% |  |
| 2020-11-27 | MRNA@2018-12-07 | MRNA | -0.11556 | 16.3% | -1.8893% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.20 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **92,829**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
