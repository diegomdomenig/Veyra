# r2_pa3_voltime_resid_s__inv

Mirror of PA3: returns x min(dv / Vbar10, 3), heavy days count more (high-volume moves revert more, PS3).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.94 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.19 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.69% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.88 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.90 | 0.75 |
| residual Sharpe after momentum and reversal | 0.94 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.93 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 0.91 | 0.68 |
| P&L t-stat, gross, unsmoothed | 2.41 | 2.07 |
| Sharpe, gross, best-net half-life | 0.99 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.15 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.11 | **0.94** | -0.01 | 0.12 | 0.10 |
| unsmoothed (h0) | 0.90 | 0.58 | 0.02 | 0.21 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.25 | 0.01 | -0.05 | 0.03 | 0.15 | -0.08 | -0.26 | -0.03 | -0.19 | 0.08 | 0.14 | 0.08 | 0.05 | -0.06 | 0.15 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 0.90 | -2.61% | 3.75% | 29.8% |
| 2 | -0.47 | 0.96 | -0.68% | 1.82% | 14.4% |
| 5 | -0.13 | 1.01 | -0.18% | 1.34% | 10.7% |
| 10 | 0.08 | 1.07 | 0.11% | 1.12% | 8.9% |
| 20 | 0.25 | 1.11 | 0.35% | 0.97% | 7.7% |
| 40 | 0.26 | 0.99 | 0.39% | 0.85% | 6.7% |
| 60 | 0.23 | 0.88 | 0.36% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.04 | 0.05 | 0.05 | 0.04 | 0.04 | 0.02 | 0.02 | 0.00 | 0.00 | -0.01 | -0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.36 | 1.27 | 3.28 | -0.89 | 2.39 | 1.49 |
| 2013 | 0.14 | 0.19 | -1.07 | 0.43 | -3.84 | 0.12 | -0.90 |
| 2014 | 0.09 | -1.16 | -2.07 | 0.69 | -2.59 | -1.27 | -1.99 |
| 2015 | -0.10 | -1.01 | -1.92 | 0.38 | -3.12 | -0.80 | -1.55 |
| 2016 | 0.03 | 0.83 | -0.12 | -0.31 | -3.29 | 1.29 | 0.43 |
| 2017 | 0.14 | 2.22 | 1.15 | -0.07 | -3.87 | 2.36 | 1.43 |
| 2018 | 0.16 | 0.41 | -0.59 | 2.10 | -1.13 | -0.29 | -1.11 |
| 2019 | -0.44 | 1.75 | 0.73 | -1.48 | -5.03 | 2.17 | 1.32 |
| 2020 | 0.15 | 2.53 | 1.98 | 1.85 | 0.49 | 2.21 | 1.73 |
| 2021 | 0.17 | 2.20 | 1.46 | 1.49 | -0.56 | 1.52 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.11

- Top 1% of name-days: 66% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.62% against 1.57%).
- Against the market: long side 0.80% a year (Sharpe 0.97), short side 0.78% (Sharpe 0.99; positive = its names lagged the market); long share 51%. Raw: long 8.64%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.65% | 0.80 | 0.34 |
| mid | 39% | 0.61% | 0.80 | 0.33 |
| high | 20% | 0.31% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.063% | -4.0% | 2014 |
| AG@2010-12-15 | AG | -0.033% | -2.1% | 2244 |
| ONCE@2015-01-30 |  | -0.032% | -2.0% | 966 |
| AVII@2004-01-02 | SRPT | 0.031% | 1.9% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.029% | 1.9% | 985 |
| PBYI@2012-10-19 | PBYI | -0.028% | -1.8% | 1972 |
| PTLA@2013-05-22 |  | -0.026% | -1.7% | 1437 |
| INCY@2004-01-02 | INCY | -0.026% | -1.6% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.026% | 1.6% | 756 |
| CCXI@2012-02-08 | CCXI | 0.025% | 1.6% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00169 | 281.1% | -0.4746% | -3.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00125 | 229.0% | -0.2852% | -1.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00222 | 86.9% | 0.1929% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1837% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00148 | 110.5% | 0.1640% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1614% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1444% | 0.9% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00223 | -63.6% | 0.1420% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00110 | 120.1% | -0.1321% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1291% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.43% against 1.39%).
- Against the market: long side 0.78% a year (Sharpe 0.95), short side 0.61% (Sharpe 0.73; positive = its names lagged the market); long share 56%. Raw: long 8.63%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.81% | 1.02 | 0.34 |
| mid | 8% | 0.11% | 0.14 | 0.33 |
| high | 34% | 0.47% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 2.7% | 2031 |
| VECO@2004-01-02 | VECO | 0.036% | 2.6% | 2491 |
| NVAX@2004-01-02 | NVAX | 0.034% | 2.5% | 960 |
| ASGN@2004-01-02 | ASGN | -0.031% | -2.3% | 2389 |
| OSTK@2004-01-02 | OSTK | -0.030% | -2.2% | 2157 |
| TK@2004-01-02 | TK | -0.030% | -2.1% | 1686 |
| ADS@2004-01-02 | ADS | -0.029% | -2.1% | 2494 |
| VRX@2004-01-02 | BHC | -0.027% | -1.9% | 2459 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.9% | 2314 |
| ICPT@2004-01-02 | ICPT | -0.026% | -1.9% | 1989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00082 | 281.1% | -0.2293% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1786% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00092 | 170.8% | 0.1571% | 1.1% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00078 | 188.8% | 0.1464% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1223% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1206% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00075 | 151.2% | 0.1141% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1133% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00087 | 112.2% | -0.0980% | -0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00102 | 86.9% | 0.0890% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.06 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **2,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
