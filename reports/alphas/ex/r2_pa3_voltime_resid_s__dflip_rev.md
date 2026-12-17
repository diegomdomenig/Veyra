# r2_pa3_voltime_resid_s__dflip_rev

Control for __dflip: the opposite assignment (mirror after calm sessions, trading time after high dispersion).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.10 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.37 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.57 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 9.7% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.29 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.00 | 0.94 |
| residual Sharpe after momentum and reversal | 1.10 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.32 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 0.97 | 1.36 |
| P&L t-stat, gross, unsmoothed | 2.57 | 2.71 |
| Sharpe, gross, best-net half-life | 1.18 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.49 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.31 | **1.10** | -0.01 | 0.22 | 0.28 |
| unsmoothed (h0) | 1.00 | 0.71 | 0.01 | 0.23 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | -0.02 | -0.10 | 0.06 | 0.13 | -0.10 | -0.43 | -0.02 | -0.16 | 0.06 | 0.17 | 0.15 | 0.05 | -0.04 | 0.28 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 1.00 | -3.14% | 4.54% | 36.1% |
| 2 | -0.23 | 1.31 | -0.35% | 2.15% | 17.1% |
| 5 | 0.16 | 1.31 | 0.24% | 1.52% | 12.0% |
| 10 | 0.25 | 1.18 | 0.40% | 1.22% | 9.7% |
| 20 | 0.23 | 0.99 | 0.39% | 1.01% | 8.0% |
| 40 | 0.12 | 0.74 | 0.22% | 0.86% | 6.8% |
| 60 | 0.07 | 0.61 | 0.13% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.13 | 0.18 | 0.19 | 0.17 | 0.13 | 0.10 | 0.09 | 0.08 | 0.08 | 0.07 | 0.03 | -0.00 | -0.00 | 0.02 | -0.01 | 0.01 | -0.02 | -0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.43 | 0.13 | 2.49 | -1.95 | 2.44 | 1.09 |
| 2013 | 0.25 | 1.31 | -1.24 | 1.47 | -3.63 | 0.88 | -0.62 |
| 2014 | 0.21 | 1.55 | -0.44 | 1.02 | -2.75 | 0.12 | -1.01 |
| 2015 | -0.08 | 1.51 | -0.59 | 1.27 | -2.85 | -0.02 | -1.15 |
| 2016 | 0.09 | 1.09 | -0.70 | 0.76 | -2.73 | 1.58 | 0.46 |
| 2017 | 0.14 | 1.22 | -1.21 | 0.53 | -4.47 | 2.13 | 0.75 |
| 2018 | 0.26 | 1.68 | -0.27 | 2.35 | -1.64 | 0.64 | -0.57 |
| 2019 | -0.35 | -0.42 | -2.70 | -0.91 | -5.36 | 1.20 | -0.12 |
| 2020 | 0.01 | 1.45 | 0.68 | 1.10 | -0.28 | 1.29 | 0.83 |
| 2021 | 0.01 | 2.18 | 0.98 | 1.23 | -1.11 | 2.52 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.31

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.05% against 2.05%).
- Against the market: long side 0.98% a year (Sharpe 1.19), short side 1.07% (Sharpe 1.25; positive = its names lagged the market); long share 48%. Raw: long 8.83%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.74% | 0.87 | 0.34 |
| mid | 37% | 0.76% | 0.95 | 0.33 |
| high | 27% | 0.55% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.031% | 1.5% | 2512 |
| LL@2007-11-09 | LL | 0.030% | 1.5% | 2074 |
| HTI@2004-11-01 | HALO | 0.028% | 1.4% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.3% | 1437 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.2% | 1825 |
| BKD@2005-11-22 | BKD | -0.024% | -1.2% | 2075 |
| BBBY@2004-01-02 | BBBY | -0.024% | -1.1% | 2491 |
| LYB@2010-10-14 | LYB | 0.023% | 1.1% | 2515 |
| TRIL@2014-12-19 | TRIL | 0.023% | 1.1% | 219 |
| CSTM@2013-05-23 | CSTM | 0.023% | 1.1% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2231% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1961% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 130.4% | 0.1480% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1382% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1261% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1229% | -0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00047 | 229.0% | -0.1072% | -0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00056 | 188.8% | 0.1054% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00087 | 119.6% | 0.1040% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00066 | 151.2% | 0.1001% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.72% against 1.65%).
- Against the market: long side 0.81% a year (Sharpe 0.94), short side 0.84% (Sharpe 0.93; positive = its names lagged the market); long share 49%. Raw: long 8.67%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.76% | 0.90 | 0.34 |
| mid | 29% | 0.47% | 0.59 | 0.33 |
| high | 25% | 0.41% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LYB@2010-10-14 | LYB | 0.028% | 1.7% | 2506 |
| FLR@2004-01-02 | FLR | -0.028% | -1.7% | 2489 |
| LL@2007-11-09 | LL | 0.027% | 1.6% | 2059 |
| SEDG@2015-03-26 | SEDG | 0.026% | 1.6% | 1424 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.6% | 1685 |
| TGI@2004-01-02 | TGI | 0.025% | 1.5% | 2482 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.5% | 2472 |
| TRIL@2014-12-19 | TRIL | 0.025% | 1.5% | 215 |
| HTI@2004-11-01 | HALO | 0.025% | 1.5% | 2506 |
| SPWRA@2008-09-30 | SPWR | 0.025% | 1.5% | 2315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00082 | 281.1% | -0.2293% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1786% | -1.1% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00078 | 188.8% | 0.1464% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1223% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1206% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00075 | 151.2% | 0.1141% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1133% | 0.7% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00146 | 76.6% | 0.1119% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1112% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00094 | 99.8% | -0.0936% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.02 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **3,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
