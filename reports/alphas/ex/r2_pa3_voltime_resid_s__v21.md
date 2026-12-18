# r2_pa3_voltime_resid_s__v21

PA3 with Vbar over 21 sessions instead of 10.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.10 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.39 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.89 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.94% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.22 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 1.17 |
| residual Sharpe after momentum and reversal | 1.10 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.27 |
| rank IC x 100 | 0.09 | 0.13 |
| IC t-stat | 1.19 | 1.47 |
| P&L t-stat, gross, unsmoothed | 2.89 | 3.07 |
| Sharpe, gross, best-net half-life | 1.17 | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.26 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.32 | **1.10** | -0.02 | 0.22 | 0.29 |
| unsmoothed (h0) | 1.22 | 0.94 | -0.00 | 0.27 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.27 | -0.02 | -0.07 | 0.05 | 0.14 | -0.07 | -0.42 | 0.03 | -0.16 | 0.07 | 0.15 | 0.12 | 0.12 | 0.01 | 0.26 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 1.22 | -2.52% | 4.37% | 34.7% |
| 2 | -0.09 | 1.32 | -0.15% | 1.98% | 15.7% |
| 5 | 0.08 | 1.17 | 0.12% | 1.40% | 11.1% |
| 10 | 0.02 | 0.91 | 0.04% | 1.15% | 9.1% |
| 20 | -0.08 | 0.65 | -0.13% | 0.98% | 7.8% |
| 40 | -0.12 | 0.48 | -0.22% | 0.86% | 6.8% |
| 60 | -0.10 | 0.43 | -0.20% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.12 | 0.16 | 0.14 | 0.13 | 0.11 | 0.10 | 0.10 | 0.09 | 0.13 | 0.12 | 0.07 | 0.06 | 0.00 | 0.01 | 0.01 | 0.00 | -0.05 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.89 | -1.11 | 0.91 | -3.31 | 1.24 | -0.18 |
| 2013 | 0.23 | 1.53 | -0.87 | 1.82 | -3.06 | 1.04 | -0.73 |
| 2014 | 0.27 | 0.84 | -1.00 | 0.82 | -2.87 | 0.45 | -0.90 |
| 2015 | 0.17 | 1.86 | -0.03 | 1.75 | -2.08 | 1.36 | 0.00 |
| 2016 | -0.21 | 0.54 | -1.20 | 0.07 | -3.44 | 0.99 | -0.30 |
| 2017 | 0.39 | 2.31 | 0.11 | 2.28 | -2.42 | 2.44 | 0.84 |
| 2018 | 0.31 | 1.77 | 0.07 | 2.62 | -0.95 | 1.14 | -0.13 |
| 2019 | -0.35 | 0.48 | -1.37 | -0.25 | -4.14 | 0.67 | -0.66 |
| 2020 | 0.14 | 1.43 | 0.74 | 1.45 | 0.23 | 1.04 | 0.47 |
| 2021 | 0.05 | 2.61 | 1.32 | 2.14 | -0.32 | 2.33 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.32

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 2.10% against 2.08%).
- Against the market: long side 0.99% a year (Sharpe 1.18), short side 1.10% (Sharpe 1.29; positive = its names lagged the market); long share 47%. Raw: long 8.87%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.46% | 0.47 | 0.34 |
| mid | 48% | 0.99% | 1.24 | 0.33 |
| high | 30% | 0.63% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.037% | 1.8% | 1319 |
| WRLD@2004-01-02 | WRLD | 0.030% | 1.5% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.029% | 1.4% | 576 |
| PRTA@2012-12-21 | PRTA | -0.028% | -1.4% | 1911 |
| INSM@2004-01-02 | INSM | 0.028% | 1.3% | 2054 |
| TGI@2004-01-02 | TGI | 0.026% | 1.3% | 2505 |
| OMER@2009-10-08 | OMER | -0.026% | -1.3% | 1742 |
| WATT@2014-03-28 | WATT | 0.025% | 1.2% | 669 |
| SPWRA@2008-09-30 | SPWR | 0.023% | 1.1% | 2324 |
| ECOM@2013-05-23 | ECOM | 0.022% | 1.1% | 673 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2632% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00113 | 140.1% | 0.1580% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00082 | 168.1% | 0.1380% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1338% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1313% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1304% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1300% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 130.4% | 0.1172% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00100 | 108.0% | -0.1080% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00110 | 95.1% | -0.1050% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.13% against 2.09%).
- Against the market: long side 1.00% a year (Sharpe 1.08), short side 1.10% (Sharpe 1.21; positive = its names lagged the market); long share 48%. Raw: long 8.88%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.44% | 0.45 | 0.34 |
| mid | 46% | 0.95% | 1.18 | 0.33 |
| high | 33% | 0.70% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.038% | 1.8% | 1309 |
| INSM@2004-01-02 | INSM | 0.026% | 1.2% | 2042 |
| SPWRA@2008-09-30 | SPWR | 0.025% | 1.2% | 2315 |
| OMER@2009-10-08 | OMER | -0.025% | -1.2% | 1734 |
| WATT@2014-03-28 | WATT | 0.025% | 1.2% | 666 |
| CLVS@2011-11-16 | CLVS | 0.024% | 1.1% | 1906 |
| CDIS@2004-01-02 | HLX | 0.024% | 1.1% | 1960 |
| CSIQ@2006-11-09 | CSIQ | 0.023% | 1.1% | 2125 |
| GLNG@2004-01-02 | GLNG | 0.023% | 1.1% | 2502 |
| TEX@2004-01-02 | TEX | 0.023% | 1.1% | 2483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2591% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1795% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1475% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1330% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1314% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1299% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1282% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1233% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1163% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1112% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.08 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **11,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
