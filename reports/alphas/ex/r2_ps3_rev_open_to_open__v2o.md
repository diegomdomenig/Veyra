# r2_ps3_rev_open_to_open__v2o

Minus the residual move from the VWAP of t-1 to the open of t (cvx of t-1 plus today's gap) over sigma: late-day pressure and the gap.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.19 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.48 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 14.0% |
| cost-model cost a year | 5.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.25% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.77 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.97 | 0.36 |
| residual Sharpe after momentum and reversal | 0.94 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.81 |
| rank IC x 100 | 0.30 | 0.34 |
| IC t-stat | 2.80 | 2.11 |
| P&L t-stat, gross, unsmoothed | 2.74 | 1.29 |
| Sharpe, gross, best-net half-life | 0.14 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.35 |
| best-net half-life | 60 | 40 |
| style R² | 0.73 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.14 | **0.94** | -0.09 | 0.58 | 0.62 |
| unsmoothed (h0) | 0.97 | 0.72 | -0.01 | 0.26 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.24 | -0.07 | -0.07 | 0.04 | 0.13 | -0.72 | -0.27 | -0.36 | -0.27 | 0.35 | 0.39 | 0.29 | 0.28 | -0.25 | 0.73 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.25 | 0.97 | -14.84% | 16.89% | 134.0% |
| 2 | -2.48 | 1.14 | -6.94% | 9.86% | 78.3% |
| 5 | -1.37 | 0.98 | -3.94% | 6.49% | 51.5% |
| 10 | -0.83 | 0.79 | -2.45% | 4.53% | 36.0% |
| 20 | -0.55 | 0.52 | -1.73% | 3.12% | 24.7% |
| 40 | -0.44 | 0.27 | -1.50% | 2.15% | 17.1% |
| 60 | -0.43 | 0.14 | -1.52% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.09 | 0.10 | -0.02 | -0.13 | 0.02 | -0.19 | -0.01 | -0.13 | -0.07 | -0.01 | -0.01 | 0.13 | 0.03 | -0.14 | -0.10 | -0.12 | 0.05 | -0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.98 | -5.44 | 0.22 | -11.80 | 1.52 | 0.70 |
| 2013 | 0.24 | 0.93 | -6.71 | 0.86 | -13.70 | 0.21 | -0.83 |
| 2014 | 0.26 | 0.05 | -5.02 | -0.32 | -10.63 | -0.12 | -1.05 |
| 2015 | 0.83 | 1.36 | -3.15 | 1.61 | -7.03 | -1.22 | -1.68 |
| 2016 | 0.32 | 1.49 | -3.50 | 1.55 | -6.86 | 1.80 | 1.04 |
| 2017 | 0.79 | 0.69 | -4.91 | 1.91 | -9.20 | -0.13 | -0.87 |
| 2018 | 0.35 | 1.44 | -4.28 | 1.48 | -9.28 | 0.45 | -0.32 |
| 2019 | -0.60 | -0.57 | -5.85 | -1.37 | -11.04 | 1.16 | 0.45 |
| 2020 | 0.85 | 2.98 | 1.32 | 2.20 | -1.34 | -0.17 | -0.49 |
| 2021 | -0.14 | 0.47 | -2.56 | 0.70 | -4.79 | -0.46 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.14

- Top 1% of name-days: 58% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.23% against 3.18%).
- Against the market: long side 1.48% a year (Sharpe 0.97), short side 1.70% (Sharpe 1.19; positive = its names lagged the market); long share 47%. Raw: long 9.35%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.78% | 0.70 | 0.34 |
| mid | 40% | 1.28% | 1.01 | 0.33 |
| high | 35% | 1.11% | 0.86 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.039% | 1.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.037% | -1.2% | 2328 |
| RETA@2016-05-26 | RETA | -0.036% | -1.1% | 838 |
| INSM@2004-01-02 | INSM | 0.031% | 1.0% | 2055 |
| IPOA@2017-09-29 | SPCE | -0.031% | -1.0% | 545 |
| AIMT@2015-08-06 |  | 0.030% | 1.0% | 936 |
| LCI@2004-01-02 | LCI | 0.030% | 0.9% | 1639 |
| CRZO@2004-01-02 |  | 0.027% | 0.9% | 2012 |
| OMER@2009-10-08 | OMER | -0.027% | -0.9% | 1742 |
| COKE@2004-01-02 | COKE | -0.027% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00217 | 171.6% | 0.3728% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00161 | 199.7% | -0.3222% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00271 | 95.2% | -0.2583% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00133 | 172.2% | 0.2291% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00154 | 103.9% | -0.1604% | -0.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00364 | -41.2% | 0.1498% | 0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00176 | -84.5% | 0.1485% | 0.5% | yes |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00167 | 84.4% | 0.1407% | 0.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00190 | -73.9% | 0.1405% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1368% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.27% against 2.29%).
- Against the market: long side 0.83% a year (Sharpe 0.64), short side 1.47% (Sharpe 1.20; positive = its names lagged the market); long share 36%. Raw: long 8.71%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.43% | 0.43 | 0.34 |
| mid | 50% | 1.15% | 0.97 | 0.33 |
| high | 31% | 0.72% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.039% | 1.7% | 2517 |
| WATT@2014-03-28 | WATT | 0.034% | 1.5% | 669 |
| CVM@2004-01-02 | CVM | 0.030% | 1.3% | 588 |
| AERI@2013-10-25 | AERI | -0.028% | -1.2% | 1723 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.2% | 2012 |
| DLPH@2017-12-05 |  | -0.026% | -1.1% | 462 |
| LCI@2004-01-02 | LCI | 0.026% | 1.1% | 1639 |
| SKX@2004-01-02 | SKX | -0.025% | -1.1% | 2517 |
| IRBT@2005-11-09 | IRBT | 0.025% | 1.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 1.1% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2989% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00222 | 95.2% | -0.2112% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00102 | 168.1% | 0.1719% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1671% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00155 | 103.9% | -0.1608% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00112 | 130.4% | -0.1459% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1451% | 0.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00228 | 59.8% | -0.1362% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00073 | 172.2% | 0.1258% | 0.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00203 | 57.0% | 0.1159% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.34 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **7,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
