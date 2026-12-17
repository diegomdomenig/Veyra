# r2_pa3_voltime_resid_s__tri0

Control for __tri: the same kernel on plain returns.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.16 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.42 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 1.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.37 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.22 | 1.19 |
| residual Sharpe after momentum and reversal | 1.16 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.45 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.33 | 1.38 |
| P&L t-stat, gross, unsmoothed | 3.12 | 3.12 |
| Sharpe, gross, best-net half-life | 1.24 | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.56 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.36 | **1.16** | -0.01 | 0.19 | 0.21 |
| unsmoothed (h0) | 1.22 | 0.95 | 0.01 | 0.26 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.02 | -0.09 | 0.04 | 0.17 | -0.11 | -0.35 | -0.01 | -0.23 | 0.08 | 0.16 | 0.12 | 0.04 | -0.05 | 0.24 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 1.22 | -2.00% | 3.87% | 30.7% |
| 2 | 0.05 | 1.34 | 0.07% | 1.84% | 14.6% |
| 5 | 0.34 | 1.36 | 0.52% | 1.35% | 10.7% |
| 10 | 0.44 | 1.32 | 0.69% | 1.13% | 9.0% |
| 20 | 0.49 | 1.24 | 0.80% | 0.98% | 7.8% |
| 40 | 0.44 | 1.06 | 0.79% | 0.86% | 6.9% |
| 60 | 0.38 | 0.93 | 0.72% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.16 | 0.16 | 0.14 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 | 0.12 | 0.07 | 0.07 | 0.02 | 0.04 | 0.04 | 0.03 | -0.01 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.22 | 0.81 | 1.93 | -1.95 | 2.43 | 1.50 |
| 2013 | 0.25 | 0.47 | -1.21 | 0.94 | -3.38 | 0.43 | -0.82 |
| 2014 | 0.35 | 0.27 | -1.01 | 1.18 | -2.02 | -0.87 | -1.69 |
| 2015 | 0.00 | 0.44 | -0.86 | 1.28 | -2.15 | -0.80 | -1.70 |
| 2016 | -0.04 | 0.73 | -0.38 | -0.05 | -2.83 | 1.36 | 0.50 |
| 2017 | 0.32 | 2.19 | 0.73 | 1.42 | -2.58 | 2.96 | 1.90 |
| 2018 | 0.22 | 1.42 | 0.19 | 2.47 | -0.52 | 0.23 | -0.69 |
| 2019 | -0.46 | 0.11 | -1.22 | -0.99 | -4.44 | 1.45 | 0.54 |
| 2020 | 0.19 | 2.22 | 1.66 | 1.88 | 0.74 | 2.23 | 1.82 |
| 2021 | 0.15 | 2.85 | 1.97 | 2.18 | 0.15 | 2.50 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.36

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 2.14% against 2.12%).
- Against the market: long side 0.96% a year (Sharpe 1.13), short side 1.17% (Sharpe 1.38; positive = its names lagged the market); long share 45%. Raw: long 8.80%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.81% | 1.00 | 0.34 |
| mid | 37% | 0.78% | 0.99 | 0.33 |
| high | 25% | 0.53% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.045% | -2.1% | 2014 |
| INSM@2004-01-02 | INSM | 0.038% | 1.8% | 2055 |
| VRX@2004-01-02 | BHC | -0.031% | -1.5% | 2517 |
| SMTC@2004-01-02 | SMTC | 0.030% | 1.4% | 2517 |
| TGI@2004-01-02 | TGI | 0.030% | 1.4% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.028% | 1.3% | 1449 |
| AG@2010-12-15 | AG | -0.027% | -1.3% | 2245 |
| HRTX@2014-01-23 | HRTX | 0.027% | 1.3% | 1616 |
| LL@2007-11-09 | LL | 0.026% | 1.2% | 2075 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.1% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00112 | 281.1% | -0.3139% | -1.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00093 | 229.0% | -0.2119% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2022% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00112 | 171.6% | 0.1927% | 0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00068 | 188.8% | 0.1279% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1222% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00106 | 110.5% | 0.1172% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00083 | 140.1% | 0.1170% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00050 | 230.9% | -0.1152% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00114 | 92.6% | -0.1059% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.16% against 2.11%).
- Against the market: long side 1.09% a year (Sharpe 1.19), short side 1.02% (Sharpe 1.11; positive = its names lagged the market); long share 52%. Raw: long 8.95%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.85% | 1.02 | 0.34 |
| mid | 25% | 0.53% | 0.63 | 0.33 |
| high | 35% | 0.73% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.043% | 2.0% | 2050 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 1.6% | 2331 |
| NVAX@2004-01-02 | NVAX | 0.033% | 1.5% | 985 |
| LL@2007-11-09 | LL | 0.031% | 1.5% | 2075 |
| ICPT@2004-01-02 | ICPT | -0.031% | -1.4% | 2009 |
| TGI@2004-01-02 | TGI | 0.031% | 1.4% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.4% | 1702 |
| TRIL@2014-12-19 | TRIL | 0.028% | 1.3% | 215 |
| TK@2004-01-02 | TK | -0.027% | -1.3% | 1742 |
| SMTC@2004-01-02 | SMTC | 0.027% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00099 | 281.1% | -0.2774% | -1.3% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00093 | 188.8% | 0.1749% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1544% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1538% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1437% | -0.7% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00059 | 229.0% | -0.1361% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1236% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1219% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1074% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00071 | 145.0% | 0.1029% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.00 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **2,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
