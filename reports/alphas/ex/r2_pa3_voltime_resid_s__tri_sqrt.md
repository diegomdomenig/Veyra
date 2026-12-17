# r2_pa3_voltime_resid_s__tri_sqrt

The __tri kernel on returns x (Vbar / dv)^0.5 clipped to [1/3, 3].

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.49** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.30 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.57 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 1.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.49 | 1.33 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.32 | 1.15 |
| residual Sharpe after momentum and reversal | 1.30 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 1.41 |
| rank IC x 100 | 0.13 | 0.12 |
| IC t-stat | 1.54 | 1.37 |
| P&L t-stat, gross, unsmoothed | 3.41 | 3.22 |
| Sharpe, gross, best-net half-life | 1.31 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.50 |
| best-net half-life | 10 | 20 |
| style R² | 0.27 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.49 | **1.30** | -0.01 | 0.23 | 0.30 |
| unsmoothed (h0) | 1.32 | 1.09 | 0.00 | 0.26 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | -0.00 | -0.10 | 0.05 | 0.15 | -0.10 | -0.41 | 0.01 | -0.20 | 0.06 | 0.15 | 0.13 | 0.04 | -0.03 | 0.27 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 1.32 | -2.03% | 4.09% | 32.4% |
| 2 | 0.17 | 1.49 | 0.27% | 1.89% | 15.0% |
| 5 | 0.42 | 1.44 | 0.67% | 1.37% | 10.8% |
| 10 | 0.46 | 1.31 | 0.75% | 1.13% | 9.0% |
| 20 | 0.44 | 1.15 | 0.75% | 0.98% | 7.8% |
| 40 | 0.37 | 0.96 | 0.69% | 0.86% | 6.9% |
| 60 | 0.31 | 0.83 | 0.62% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.20 | 0.20 | 0.18 | 0.15 | 0.15 | 0.14 | 0.13 | 0.14 | 0.14 | 0.08 | 0.08 | 0.03 | 0.06 | 0.05 | 0.04 | -0.01 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.33 | -0.52 | 1.04 | -2.83 | 2.00 | 0.89 |
| 2013 | 0.28 | 1.08 | -1.17 | 1.30 | -3.27 | 0.70 | -0.72 |
| 2014 | 0.44 | 1.32 | -0.41 | 1.37 | -2.02 | -0.10 | -1.12 |
| 2015 | 0.12 | 1.75 | -0.04 | 1.89 | -1.72 | 0.28 | -0.81 |
| 2016 | -0.13 | 0.64 | -0.84 | 0.14 | -2.83 | 1.40 | 0.42 |
| 2017 | 0.41 | 2.26 | 0.19 | 2.18 | -2.24 | 2.92 | 1.66 |
| 2018 | 0.29 | 2.04 | 0.43 | 2.75 | -0.45 | 0.82 | -0.26 |
| 2019 | -0.38 | 0.10 | -1.70 | -0.46 | -4.11 | 0.97 | -0.13 |
| 2020 | 0.13 | 1.74 | 1.07 | 1.52 | 0.36 | 1.64 | 1.21 |
| 2021 | 0.18 | 3.14 | 2.00 | 2.65 | 0.49 | 2.96 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.49

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 2.44% against 2.41%).
- Against the market: long side 1.16% a year (Sharpe 1.33), short side 1.25% (Sharpe 1.44; positive = its names lagged the market); long share 48%. Raw: long 9.01%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.76% | 0.90 | 0.34 |
| mid | 40% | 0.96% | 1.19 | 0.33 |
| high | 29% | 0.69% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.7% | 2054 |
| TGI@2004-01-02 | TGI | 0.032% | 1.3% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.029% | -1.2% | 1932 |
| SMTC@2004-01-02 | SMTC | 0.029% | 1.2% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.2% | 2013 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.1% | 2331 |
| HRTX@2014-01-23 | HRTX | 0.028% | 1.1% | 1616 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.1% | 1449 |
| HP@2004-01-02 | HP | 0.025% | 1.1% | 2517 |
| TRIL@2014-12-19 | TRIL | 0.025% | 1.0% | 219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00103 | 281.1% | -0.2907% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00079 | 229.0% | -0.1816% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1633% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1564% | 0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00074 | 188.8% | 0.1406% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1391% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1356% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1255% | 0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00148 | 76.2% | 0.1127% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1117% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.32

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.38% against 2.31%).
- Against the market: long side 1.18% a year (Sharpe 1.26), short side 1.13% (Sharpe 1.24; positive = its names lagged the market); long share 51%. Raw: long 9.03%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.80% | 0.94 | 0.34 |
| mid | 34% | 0.77% | 0.93 | 0.33 |
| high | 32% | 0.74% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.5% | 2050 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.4% | 2331 |
| TGI@2004-01-02 | TGI | 0.031% | 1.4% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.028% | 1.2% | 1319 |
| ICPT@2004-01-02 | ICPT | -0.027% | -1.2% | 2009 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.1% | 1702 |
| LL@2007-11-09 | LL | 0.026% | 1.1% | 2075 |
| SNCR@2006-06-15 | SNCR | -0.026% | -1.1% | 1602 |
| HP@2004-01-02 | HP | 0.026% | 1.1% | 2517 |
| SMTC@2004-01-02 | SMTC | 0.026% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00102 | 281.1% | -0.2862% | -1.2% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00081 | 188.8% | 0.1524% | 0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00065 | 229.0% | -0.1487% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1414% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1414% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00106 | 130.4% | 0.1381% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1378% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1223% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1113% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00076 | 145.0% | 0.1108% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.06 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **3,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
