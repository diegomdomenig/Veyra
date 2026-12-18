# r2_pa3_voltime_resid_s__tri0

Control for __tri: the same kernel on plain returns.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.39** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.15 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.44 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.20% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.39 | 1.40 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.25 | 1.30 |
| residual Sharpe after momentum and reversal | 1.15 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 1.46 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.34 | 1.44 |
| P&L t-stat, gross, unsmoothed | 3.04 | 3.10 |
| Sharpe, gross, best-net half-life | 1.22 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.55 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.39 | **1.15** | -0.00 | 0.23 | 0.28 |
| unsmoothed (h0) | 1.25 | 0.97 | 0.01 | 0.29 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.31 | 0.01 | -0.08 | 0.04 | 0.19 | -0.10 | -0.34 | 0.01 | -0.23 | 0.10 | 0.17 | 0.12 | 0.12 | -0.05 | 0.24 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 1.25 | -1.88% | 3.86% | 30.6% |
| 2 | 0.10 | 1.39 | 0.17% | 1.84% | 14.6% |
| 5 | 0.35 | 1.38 | 0.55% | 1.35% | 10.7% |
| 10 | 0.43 | 1.31 | 0.68% | 1.13% | 9.0% |
| 20 | 0.47 | 1.22 | 0.78% | 0.98% | 7.8% |
| 40 | 0.45 | 1.08 | 0.81% | 0.86% | 6.9% |
| 60 | 0.41 | 0.97 | 0.79% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.14 | 0.16 | 0.15 | 0.14 | 0.13 | 0.11 | 0.10 | 0.09 | 0.10 | 0.11 | 0.07 | 0.07 | 0.02 | 0.03 | 0.03 | 0.03 | -0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 2.19 | 0.22 | 2.11 | -1.90 | 2.75 | 1.82 |
| 2013 | 0.24 | 0.81 | -1.41 | 1.01 | -3.33 | 0.16 | -1.12 |
| 2014 | 0.29 | 0.76 | -0.95 | 0.92 | -2.32 | -0.77 | -1.63 |
| 2015 | 0.04 | 1.01 | -0.73 | 1.42 | -2.02 | -1.15 | -2.04 |
| 2016 | 0.03 | 0.65 | -0.88 | 0.33 | -2.67 | 1.35 | 0.46 |
| 2017 | 0.32 | 1.78 | -0.15 | 1.50 | -2.44 | 3.01 | 1.95 |
| 2018 | 0.21 | 1.89 | 0.33 | 2.48 | -0.53 | 0.33 | -0.57 |
| 2019 | -0.50 | -0.45 | -2.18 | -1.01 | -4.45 | 1.48 | 0.57 |
| 2020 | 0.19 | 2.22 | 1.57 | 2.03 | 0.97 | 2.10 | 1.70 |
| 2021 | 0.15 | 2.62 | 1.51 | 1.98 | -0.12 | 2.56 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.39

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 2.27% against 2.25%).
- Against the market: long side 1.08% a year (Sharpe 1.25), short side 1.18% (Sharpe 1.33; positive = its names lagged the market); long share 48%. Raw: long 8.96%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.76% | 0.88 | 0.34 |
| mid | 32% | 0.73% | 0.91 | 0.33 |
| high | 34% | 0.77% | 0.98 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.044% | 2.0% | 2054 |
| ICPT@2012-10-11 | ICPT | -0.036% | -1.6% | 2013 |
| TGI@2004-01-02 | TGI | 0.034% | 1.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.4% | 2331 |
| HRTX@2014-01-23 | HRTX | 0.029% | 1.3% | 1616 |
| LL@2007-11-09 | LL | 0.029% | 1.3% | 2075 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.2% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.2% | 1449 |
| VRX@2004-01-02 | BHC | -0.026% | -1.2% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.2% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2772% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1682% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1597% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00112 | 112.2% | -0.1255% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1241% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1134% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1092% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00063 | 170.8% | 0.1069% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00092 | 112.4% | -0.1037% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00089 | 110.5% | 0.0984% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.26% against 2.22%).
- Against the market: long side 1.16% a year (Sharpe 1.25), short side 1.06% (Sharpe 1.12; positive = its names lagged the market); long share 52%. Raw: long 9.04%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.74% | 0.83 | 0.34 |
| mid | 29% | 0.64% | 0.77 | 0.33 |
| high | 38% | 0.85% | 1.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.044% | 2.0% | 2050 |
| TGI@2004-01-02 | TGI | 0.034% | 1.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 1.4% | 2331 |
| LL@2007-11-09 | LL | 0.031% | 1.4% | 2075 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.3% | 2009 |
| NVAX@2004-01-02 | NVAX | 0.030% | 1.3% | 985 |
| TK@2004-01-02 | TK | -0.026% | -1.2% | 1742 |
| TEX@2004-01-02 | TEX | 0.026% | 1.2% | 2517 |
| HA@2004-01-02 | HA | -0.025% | -1.1% | 2370 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2704% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1508% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1374% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1374% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1255% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 130.4% | 0.1220% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1109% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00076 | 140.1% | 0.1059% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.1003% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00085 | 112.4% | -0.0951% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.01 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **11,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
