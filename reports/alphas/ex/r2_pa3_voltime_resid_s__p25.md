# r2_pa3_voltime_resid_s__p25

PA3 with the weight (Vbar / dv)^0.25, clipped to [1/3, 3] (exponent plateau).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.18 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.47 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.34 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.21 | 1.14 |
| residual Sharpe after momentum and reversal | 1.18 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.43 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.41 | 1.45 |
| P&L t-stat, gross, unsmoothed | 3.05 | 3.04 |
| Sharpe, gross, best-net half-life | 1.29 | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.49 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.39 | **1.18** | -0.00 | 0.25 | 0.32 |
| unsmoothed (h0) | 1.21 | 0.94 | 0.01 | 0.28 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.30 | 0.00 | -0.09 | 0.04 | 0.16 | -0.07 | -0.42 | 0.02 | -0.19 | 0.05 | 0.15 | 0.11 | 0.03 | -0.02 | 0.27 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 1.21 | -2.37% | 4.25% | 33.8% |
| 2 | 0.03 | 1.39 | 0.04% | 1.96% | 15.6% |
| 5 | 0.32 | 1.37 | 0.50% | 1.41% | 11.2% |
| 10 | 0.41 | 1.29 | 0.65% | 1.16% | 9.2% |
| 20 | 0.40 | 1.14 | 0.68% | 0.99% | 7.9% |
| 40 | 0.35 | 0.96 | 0.64% | 0.87% | 6.9% |
| 60 | 0.31 | 0.85 | 0.60% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.18 | 0.18 | 0.17 | 0.15 | 0.14 | 0.14 | 0.11 | 0.13 | 0.13 | 0.09 | 0.07 | 0.03 | 0.05 | 0.04 | 0.03 | -0.02 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.81 | -0.20 | 1.95 | -2.22 | 2.09 | 0.92 |
| 2013 | 0.25 | 0.99 | -1.36 | 1.27 | -3.48 | 0.58 | -0.89 |
| 2014 | 0.30 | 0.91 | -0.85 | 0.86 | -2.54 | -0.52 | -1.57 |
| 2015 | 0.12 | 1.42 | -0.49 | 1.64 | -2.14 | -0.06 | -1.22 |
| 2016 | -0.11 | 0.58 | -0.98 | 0.02 | -3.15 | 1.32 | 0.30 |
| 2017 | 0.38 | 1.84 | -0.29 | 1.52 | -2.94 | 2.82 | 1.51 |
| 2018 | 0.30 | 2.10 | 0.40 | 2.83 | -0.54 | 0.93 | -0.17 |
| 2019 | -0.41 | 0.01 | -1.87 | -0.59 | -4.46 | 1.06 | -0.07 |
| 2020 | 0.15 | 1.85 | 1.17 | 1.62 | 0.41 | 1.86 | 1.40 |
| 2021 | 0.09 | 2.66 | 1.51 | 1.94 | -0.26 | 2.80 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.39

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 2.30% against 2.26%).
- Against the market: long side 1.14% a year (Sharpe 1.32), short side 1.11% (Sharpe 1.30; positive = its names lagged the market); long share 51%. Raw: long 8.99%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.71% | 0.87 | 0.34 |
| mid | 38% | 0.85% | 1.04 | 0.33 |
| high | 31% | 0.70% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.8% | 2050 |
| TGI@2004-01-02 | TGI | 0.033% | 1.5% | 2513 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.4% | 2331 |
| ICPT@2004-01-02 | ICPT | -0.030% | -1.3% | 2013 |
| NVAX@2004-01-02 | NVAX | 0.029% | 1.3% | 978 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.3% | 1616 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.3% | 2470 |
| PRTA@2012-12-21 | PRTA | -0.028% | -1.3% | 1930 |
| SEDG@2015-03-26 | SEDG | 0.025% | 1.1% | 1449 |
| KMRT@2004-01-02 | SHLD | -0.025% | -1.1% | 1460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2694% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00086 | 229.0% | -0.1970% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1686% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00078 | 171.6% | 0.1336% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1295% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1173% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00067 | 170.8% | 0.1146% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1136% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00075 | 151.2% | -0.1127% | -0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00059 | 188.8% | 0.1121% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 2.20% against 2.13%).
- Against the market: long side 1.12% a year (Sharpe 1.20), short side 1.02% (Sharpe 1.10; positive = its names lagged the market); long share 52%. Raw: long 8.97%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.82% | 0.98 | 0.34 |
| mid | 29% | 0.61% | 0.72 | 0.33 |
| high | 33% | 0.70% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 1.9% | 2038 |
| SPWRA@2008-09-30 | SPWR | 0.036% | 1.7% | 2325 |
| NVAX@2004-01-02 | NVAX | 0.034% | 1.6% | 961 |
| TGI@2004-01-02 | TGI | 0.030% | 1.4% | 2482 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.3% | 1695 |
| ICPT@2004-01-02 | ICPT | -0.027% | -1.3% | 2001 |
| SMTC@2004-01-02 | SMTC | 0.027% | 1.2% | 2412 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.2% | 1613 |
| SNTA@2007-02-06 | MDGL | 0.025% | 1.2% | 1270 |
| TK@2004-01-02 | TK | -0.025% | -1.2% | 1709 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00091 | 281.1% | -0.2556% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00073 | 229.0% | -0.1681% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1521% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00086 | 170.8% | 0.1465% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1348% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 130.4% | 0.1344% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1222% | 0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00063 | 188.8% | 0.1193% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1081% | 0.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00138 | 76.6% | 0.1058% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.04 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **3,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
