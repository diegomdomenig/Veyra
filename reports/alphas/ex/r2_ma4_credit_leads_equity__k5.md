# r2_ma4_credit_leads_equity__k5

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 5).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 14% / -10% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.13 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.02 | 0.02 |
| residual Sharpe after momentum and reversal | 0.12 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.14 |
| rank IC x 100 | 0.03 | 0.10 |
| IC t-stat | 0.28 | 0.58 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.05 |
| Sharpe, gross, best-net half-life | 0.21 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.12** | 0.18 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.02 | 0.10 | 0.02 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.12 | 0.00 | 0.04 | -0.08 | 0.35 | 0.05 | 0.29 | 0.01 | -0.22 | -0.30 | -0.20 | -0.26 | 0.21 | 0.25 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.82 | 0.02 | -5.74% | 5.53% | 43.9% |
| 2 | -2.46 | -0.27 | -5.10% | 4.31% | 34.2% |
| 5 | -1.81 | 0.01 | -3.63% | 3.41% | 27.0% |
| 10 | -1.62 | -0.16 | -3.25% | 2.68% | 21.3% |
| 20 | -1.00 | 0.09 | -1.97% | 1.90% | 15.1% |
| 40 | -0.63 | 0.17 | -1.25% | 1.34% | 10.6% |
| 60 | -0.49 | 0.21 | -0.98% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.13 | 0.04 | -0.14 | -0.20 | -0.09 | -0.06 | -0.12 | -0.15 | -0.12 | -0.02 | 0.01 | -0.02 | -0.13 | -0.09 | -0.00 | -0.00 | 0.06 | 0.15 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.14 | -1.19 | -0.96 | -6.36 | 0.14 | -1.19 |
| 2013 | 0.02 | -0.16 | -1.70 | 0.50 | -4.67 | -0.16 | -1.70 |
| 2014 | -0.51 | 0.33 | -0.64 | -1.73 | -6.81 | 0.33 | -0.64 |
| 2015 | 0.26 | -0.78 | -1.53 | -0.29 | -2.59 | -0.78 | -1.53 |
| 2016 | 0.24 | -0.24 | -0.87 | 0.91 | -1.21 | -0.24 | -0.87 |
| 2017 | 0.09 | 0.21 | -0.59 | 0.61 | -3.06 | 0.21 | -0.59 |
| 2018 | 0.33 | 0.29 | -0.77 | 1.22 | -2.38 | 0.29 | -0.77 |
| 2019 | -0.08 | 1.45 | 0.98 | -0.33 | -3.15 | 1.45 | 0.98 |
| 2020 | -0.07 | 1.45 | 1.13 | -0.39 | -2.25 | 1.45 | 1.13 |
| 2021 | 0.24 | -0.54 | -1.24 | 0.39 | -2.20 | -0.54 | -1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: 61% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.46% against 0.42%).
- Against the market: long side 0.69% a year (Sharpe 0.59), short side -0.27% (Sharpe -0.20; positive = its names lagged the market); long share 166%. Raw: long 8.55%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.21% | 0.22 | 0.32 |
| mid | 8% | 0.03% | 0.03 | 0.33 |
| high | 43% | 0.18% | 0.16 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | -0.096% | -22.9% | 1136 |
| CYH@2004-01-02 | CYH | -0.060% | -14.4% | 1699 |
| ONE@2010-06-17 | ONE | 0.057% | 13.6% | 396 |
| CCXI@2012-02-08 | CCXI | -0.056% | -13.2% | 160 |
| APPY@2007-08-28 | RIOT | 0.052% | 12.5% | 251 |
| XENT@2014-07-24 | XENT | 0.051% | 12.2% | 1299 |
| NVTA@2015-02-12 | NVTA | 0.047% | 11.1% | 501 |
| MNDL@2013-06-12 | APPS | -0.038% | -9.2% | 270 |
| TLRY@2018-07-19 | TLRY | -0.038% | -9.0% | 291 |
| GPRO@2014-06-26 | GPRO | 0.038% | 9.0% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.01363 | 37.8% | -0.5149% | -12.3% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.02187 | 22.5% | -0.4930% | -11.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01049 | -41.2% | 0.4320% | 10.3% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01865 | -19.1% | 0.3570% | 8.5% |  |
| 2015-11-05 | SFM@2013-08-01 | SFM | 0.02237 | 15.7% | 0.3522% | 8.4% |  |
| 2021-05-05 | CYH@2004-01-02 | CYH | -0.02906 | 10.8% | -0.3141% | -7.5% |  |
| 2015-11-05 | BLUE@2013-06-19 | BLUE | -0.01334 | -22.0% | 0.2928% | 7.0% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | -0.00951 | 30.3% | -0.2885% | -6.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00300 | 96.0% | -0.2877% | -6.9% |  |
| 2017-02-28 | INCR@2014-11-07 | INCR | -0.01259 | -22.8% | 0.2871% | 6.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -698% of the gross P&L (11% of the absolute contributions); top 10 names: 255%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.11% against 0.04%).
- Against the market: long side 0.66% a year (Sharpe 0.52), short side -0.61% (Sharpe -0.47; positive = its names lagged the market); long share 1504%. Raw: long 8.54%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1176% | -0.48% | -0.58 | 0.31 |
| mid | 748% | 0.30% | 0.33 | 0.33 |
| high | 528% | 0.21% | 0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CARA@2014-01-31 | CARA | 0.033% | 82.4% | 1257 |
| RRGB@2004-01-02 | RRGB | -0.030% | -73.5% | 2517 |
| SZI@2004-05-12 | XPO | 0.027% | 67.3% | 2055 |
| OSTK@2004-01-02 | OSTK | 0.026% | 65.4% | 2176 |
| BYD@2004-01-02 | BYD | -0.026% | -63.9% | 2517 |
| X@2004-01-02 | X | 0.025% | 62.8% | 2517 |
| WTW@2004-01-02 | WW | 0.024% | 58.2% | 2411 |
| DK@2006-05-04 | DK | -0.023% | -57.1% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.023% | 56.9% | 1824 |
| JCP@2004-01-02 | JCP | 0.023% | 56.6% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2340% | -57.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00202 | 88.3% | -0.1782% | -44.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00208 | -84.5% | 0.1758% | 43.5% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00180 | 95.2% | -0.1712% | -42.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00164 | 92.7% | -0.1522% | -37.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00132 | 103.9% | 0.1376% | 34.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00078 | 171.6% | -0.1343% | -33.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00151 | -86.4% | -0.1303% | -32.2% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00107 | 112.2% | -0.1203% | -29.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00159 | 74.1% | 0.1181% | 29.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **14,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
