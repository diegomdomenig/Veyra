# r2_pa3_voltime_resid_s__sqrt

PA3 with the weight (Vbar / dv)^0.5, clipped to [1/3, 3]: half-strength trading time.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.21 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.50 / 1.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 9.2% |
| cost-model cost a year | 2.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 1.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 1.35 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.27 | 1.23 |
| residual Sharpe after momentum and reversal | 1.21 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.41 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 1.35 | 1.50 |
| P&L t-stat, gross, unsmoothed | 3.02 | 3.09 |
| Sharpe, gross, best-net half-life | 1.20 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.44 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.43 | **1.21** | -0.01 | 0.25 | 0.33 |
| unsmoothed (h0) | 1.27 | 1.00 | 0.00 | 0.31 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.30 | -0.01 | -0.09 | 0.06 | 0.17 | -0.09 | -0.42 | 0.03 | -0.20 | 0.09 | 0.16 | 0.13 | 0.12 | -0.02 | 0.28 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 1.27 | -2.29% | 4.32% | 34.3% |
| 2 | 0.08 | 1.43 | 0.13% | 1.98% | 15.7% |
| 5 | 0.31 | 1.35 | 0.49% | 1.41% | 11.2% |
| 10 | 0.33 | 1.20 | 0.54% | 1.16% | 9.2% |
| 20 | 0.29 | 1.01 | 0.50% | 0.99% | 7.8% |
| 40 | 0.25 | 0.84 | 0.46% | 0.86% | 6.9% |
| 60 | 0.23 | 0.76 | 0.45% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.14 | 0.17 | 0.17 | 0.17 | 0.14 | 0.12 | 0.12 | 0.09 | 0.12 | 0.13 | 0.09 | 0.07 | 0.02 | 0.03 | 0.03 | 0.03 | -0.03 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.48 | -0.54 | 1.47 | -2.75 | 1.99 | 0.84 |
| 2013 | 0.28 | 1.47 | -0.94 | 1.73 | -3.11 | 0.55 | -0.97 |
| 2014 | 0.22 | 0.70 | -1.11 | 0.63 | -2.88 | -0.40 | -1.48 |
| 2015 | 0.19 | 1.65 | -0.30 | 1.96 | -1.88 | -0.04 | -1.19 |
| 2016 | -0.11 | 0.81 | -0.88 | 0.43 | -3.05 | 1.55 | 0.49 |
| 2017 | 0.42 | 2.32 | 0.13 | 2.23 | -2.41 | 2.92 | 1.62 |
| 2018 | 0.32 | 2.10 | 0.41 | 2.96 | -0.48 | 0.81 | -0.27 |
| 2019 | -0.41 | 0.21 | -1.64 | -0.66 | -4.54 | 0.92 | -0.19 |
| 2020 | 0.11 | 1.73 | 1.09 | 1.57 | 0.45 | 1.48 | 1.05 |
| 2021 | 0.10 | 2.81 | 1.59 | 2.04 | -0.30 | 2.73 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.43

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.37% against 2.35%).
- Against the market: long side 1.14% a year (Sharpe 1.31), short side 1.22% (Sharpe 1.38; positive = its names lagged the market); long share 48%. Raw: long 9.02%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.64% | 0.70 | 0.34 |
| mid | 39% | 0.92% | 1.15 | 0.33 |
| high | 34% | 0.79% | 1.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 1.6% | 2053 |
| TGI@2004-01-02 | TGI | 0.035% | 1.5% | 2510 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.2% | 2013 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.2% | 2328 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.1% | 1616 |
| SNTA@2007-02-06 | MDGL | 0.026% | 1.1% | 1309 |
| TLRY@2018-07-19 | TLRY | 0.025% | 1.0% | 588 |
| SEDG@2015-03-26 | SEDG | 0.024% | 1.0% | 1448 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.0% | 2482 |
| WRLD@2004-01-02 | WRLD | 0.024% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2787% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1323% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1311% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1287% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1229% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00087 | 140.1% | 0.1225% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00070 | 168.1% | 0.1176% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00078 | 151.2% | -0.1172% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1123% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00110 | 92.6% | -0.1016% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.27

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 2.32% against 2.28%).
- Against the market: long side 1.18% a year (Sharpe 1.24), short side 1.11% (Sharpe 1.17; positive = its names lagged the market); long share 51%. Raw: long 9.06%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.62% | 0.65 | 0.34 |
| mid | 36% | 0.83% | 1.00 | 0.33 |
| high | 37% | 0.84% | 1.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.5% | 2040 |
| TGI@2004-01-02 | TGI | 0.031% | 1.4% | 2462 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.3% | 2316 |
| WATT@2014-03-28 | WATT | 0.030% | 1.3% | 667 |
| SNTA@2007-02-06 | MDGL | 0.028% | 1.2% | 1284 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.2% | 963 |
| SNCR@2006-06-15 | SNCR | -0.027% | -1.2% | 1598 |
| TEX@2004-01-02 | TEX | 0.027% | 1.2% | 2481 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1614 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.1% | 2428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2633% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1481% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1475% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1304% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1274% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1241% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00053 | 199.7% | -0.1060% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00061 | 171.6% | 0.1043% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1014% | -0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00105 | 96.0% | -0.1010% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.06 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **10,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
