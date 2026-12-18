# r2_pa3_voltime_resid_s__sqrt_idio

__sqrt with the volume ratio net of the market's: dv / Vbar10 over its cross-sectional median that day.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.22 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.50 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.09% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 1.37 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.27 | 1.24 |
| residual Sharpe after momentum and reversal | 1.22 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.44 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 1.18 | 1.35 |
| P&L t-stat, gross, unsmoothed | 2.99 | 3.08 |
| Sharpe, gross, best-net half-life | 1.23 | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.41 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.43 | **1.22** | -0.01 | 0.25 | 0.32 |
| unsmoothed (h0) | 1.27 | 0.99 | 0.00 | 0.31 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | -0.02 | -0.08 | 0.06 | 0.17 | -0.09 | -0.42 | 0.03 | -0.21 | 0.09 | 0.16 | 0.12 | 0.13 | -0.03 | 0.28 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 1.27 | -2.33% | 4.32% | 34.3% |
| 2 | 0.05 | 1.43 | 0.09% | 1.98% | 15.7% |
| 5 | 0.30 | 1.37 | 0.47% | 1.41% | 11.2% |
| 10 | 0.34 | 1.23 | 0.54% | 1.16% | 9.2% |
| 20 | 0.32 | 1.07 | 0.53% | 0.99% | 7.9% |
| 40 | 0.29 | 0.90 | 0.53% | 0.86% | 6.9% |
| 60 | 0.28 | 0.82 | 0.53% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.16 | 0.15 | 0.15 | 0.13 | 0.11 | 0.12 | 0.09 | 0.12 | 0.12 | 0.08 | 0.07 | 0.01 | 0.02 | 0.02 | 0.03 | -0.03 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.35 | -0.69 | 1.46 | -2.81 | 1.86 | 0.70 |
| 2013 | 0.26 | 1.29 | -1.12 | 1.59 | -3.26 | 0.51 | -0.99 |
| 2014 | 0.20 | 0.66 | -1.14 | 0.54 | -2.90 | -0.40 | -1.50 |
| 2015 | 0.13 | 1.71 | -0.27 | 1.94 | -1.98 | -0.09 | -1.27 |
| 2016 | -0.10 | 0.79 | -0.89 | 0.31 | -3.16 | 1.49 | 0.44 |
| 2017 | 0.31 | 1.92 | -0.30 | 1.76 | -2.95 | 2.59 | 1.27 |
| 2018 | 0.32 | 2.31 | 0.55 | 3.16 | -0.41 | 0.96 | -0.14 |
| 2019 | -0.38 | 0.35 | -1.53 | -0.45 | -4.37 | 1.19 | 0.07 |
| 2020 | 0.10 | 1.80 | 1.14 | 1.66 | 0.51 | 1.58 | 1.13 |
| 2021 | 0.11 | 2.84 | 1.60 | 2.06 | -0.31 | 2.86 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.43

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.34% against 2.32%).
- Against the market: long side 1.14% a year (Sharpe 1.33), short side 1.18% (Sharpe 1.36; positive = its names lagged the market); long share 49%. Raw: long 9.02%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.63% | 0.68 | 0.34 |
| mid | 38% | 0.88% | 1.10 | 0.33 |
| high | 35% | 0.81% | 1.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 1.7% | 2053 |
| TGI@2004-01-02 | TGI | 0.037% | 1.6% | 2510 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.2% | 1616 |
| WRLD@2004-01-02 | WRLD | 0.027% | 1.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.1% | 2328 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.1% | 2487 |
| SNTA@2007-02-06 | MDGL | 0.025% | 1.1% | 1306 |
| ICPT@2012-10-11 | ICPT | -0.025% | -1.1% | 2013 |
| SEDG@2015-03-26 | SEDG | 0.024% | 1.0% | 1449 |
| CONN@2004-01-02 | CONN | 0.023% | 1.0% | 1962 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2662% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1463% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1359% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1303% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1270% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1251% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1216% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1126% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00048 | 230.9% | -0.1097% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00062 | 168.1% | 0.1035% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.27

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.29% against 2.25%).
- Against the market: long side 1.20% a year (Sharpe 1.27), short side 1.06% (Sharpe 1.14; positive = its names lagged the market); long share 53%. Raw: long 9.08%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.62% | 0.66 | 0.34 |
| mid | 35% | 0.79% | 0.95 | 0.33 |
| high | 38% | 0.84% | 1.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 1.7% | 2034 |
| TGI@2004-01-02 | TGI | 0.032% | 1.4% | 2464 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.3% | 2316 |
| CLVS@2011-11-16 | CLVS | 0.028% | 1.3% | 1884 |
| SNTA@2007-02-06 | MDGL | 0.028% | 1.2% | 1285 |
| WATT@2014-03-28 | WATT | 0.028% | 1.2% | 663 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.2% | 1614 |
| SNCR@2006-06-15 | SNCR | -0.027% | -1.2% | 1598 |
| TEX@2004-01-02 | TEX | 0.027% | 1.2% | 2475 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.1% | 956 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2505% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1469% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1303% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00076 | 168.1% | 0.1284% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1244% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1240% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1103% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00054 | 193.5% | -0.1049% | -0.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00107 | 96.0% | -0.1023% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00081 | 124.5% | 0.1003% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.04 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **10,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
