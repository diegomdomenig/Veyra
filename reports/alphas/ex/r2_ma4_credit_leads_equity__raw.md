# r2_ma4_credit_leads_equity__raw

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 3) with the un-demeaned shrunk exposure B.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 14% / 25% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.15 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | -0.16 | -0.26 |
| residual Sharpe after momentum and reversal | 0.25 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.17 |
| rank IC x 100 | -0.01 | -0.07 |
| IC t-stat | -0.08 | -0.39 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.76 |
| Sharpe, gross, best-net half-life | 0.31 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.25** | 0.20 | -0.06 | 0.21 |
| unsmoothed (h0) | -0.16 | -0.09 | 0.02 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.11 | -0.02 | 0.06 | -0.07 | 0.38 | 0.09 | 0.28 | 0.01 | -0.24 | -0.34 | -0.23 | -0.27 | 0.21 | 0.28 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.78 | -0.16 | -8.18% | 7.60% | 60.3% |
| 2 | -2.94 | -0.03 | -6.31% | 5.99% | 47.6% |
| 5 | -2.20 | -0.01 | -4.62% | 4.36% | 34.6% |
| 10 | -2.00 | -0.34 | -4.06% | 3.14% | 24.9% |
| 20 | -1.39 | -0.08 | -2.75% | 2.34% | 18.6% |
| 40 | -0.78 | 0.16 | -1.56% | 1.64% | 13.0% |
| 60 | -0.47 | 0.31 | -0.94% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | 0.13 | -0.09 | -0.09 | -0.19 | -0.06 | -0.04 | -0.07 | -0.10 | -0.16 | 0.00 | -0.03 | -0.09 | -0.05 | 0.01 | -0.02 | -0.05 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.93 | -2.55 | -1.83 | -7.54 | -0.93 | -2.55 |
| 2013 | 0.11 | -0.54 | -1.99 | 0.59 | -6.25 | -0.54 | -1.99 |
| 2014 | -0.27 | 1.45 | -0.01 | -0.77 | -7.19 | 1.45 | -0.01 |
| 2015 | 0.63 | 0.49 | -0.16 | 0.65 | -1.89 | 0.49 | -0.16 |
| 2016 | -0.69 | -1.24 | -1.92 | -1.25 | -4.17 | -1.24 | -1.92 |
| 2017 | -0.01 | 0.76 | -0.02 | 1.19 | -3.46 | 0.76 | -0.02 |
| 2018 | 0.37 | 0.11 | -0.94 | 1.20 | -3.62 | 0.11 | -0.94 |
| 2019 | -0.11 | 1.18 | 0.51 | -0.58 | -4.71 | 1.18 | 0.51 |
| 2020 | 0.02 | 1.15 | 0.80 | -0.56 | -2.62 | 1.15 | 0.80 |
| 2021 | 0.16 | 0.54 | -0.50 | 0.21 | -3.46 | 0.54 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: 11% of the gross P&L (14% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.58% against 0.62%).
- Against the market: long side 0.98% a year (Sharpe 0.78), short side -0.36% (Sharpe -0.26; positive = its names lagged the market); long share 159%. Raw: long 8.85%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.19% | 0.20 | 0.31 |
| mid | 2% | 0.01% | 0.01 | 0.33 |
| high | 67% | 0.42% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | -0.070% | -11.3% | 1136 |
| GME@2004-01-02 | GME | 0.065% | 10.4% | 2285 |
| XENT@2014-07-24 | XENT | 0.052% | 8.3% | 1299 |
| CCXI@2012-02-08 | CCXI | -0.047% | -7.5% | 162 |
| ADPT@2014-06-25 | ADPT | -0.043% | -6.9% | 124 |
| RNG@2013-09-27 | RNG | 0.042% | 6.7% | 1299 |
| CARA@2014-01-31 | CARA | 0.041% | 6.6% | 1257 |
| GPRO@2014-06-26 | GPRO | 0.041% | 6.6% | 926 |
| NVTA@2015-02-12 | NVTA | 0.039% | 6.2% | 501 |
| APPY@2007-08-28 | RIOT | 0.037% | 6.0% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.02381 | 22.5% | -0.5367% | -8.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00399 | 96.0% | -0.3834% | -6.2% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | -0.01142 | -25.4% | 0.2899% | 4.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00671 | -41.2% | 0.2764% | 4.5% |  |
| 2017-02-28 | INCR@2014-11-07 | INCR | -0.01096 | -22.8% | 0.2500% | 4.0% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01289 | -19.1% | 0.2467% | 4.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00384 | -62.9% | -0.2419% | -3.9% |  |
| 2016-05-09 | OVAS@2013-04-30 | OVAS | 0.01538 | 15.5% | 0.2388% | 3.8% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00608 | 37.8% | -0.2298% | -3.7% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.01998 | -11.1% | 0.2225% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 122% of the gross P&L (12% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.22% against -0.33%).
- Against the market: long side 0.64% a year (Sharpe 0.46), short side -0.97% (Sharpe -0.70; positive = its names lagged the market); long share -193%. Raw: long 8.52%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 182% | -0.60% | -0.67 | 0.30 |
| mid | -15% | 0.05% | 0.05 | 0.33 |
| high | -67% | 0.22% | 0.17 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COHR@2004-01-02 | COHR | 0.039% | -11.8% | 2517 |
| PFGC@2015-10-01 | PFGC | 0.034% | -10.4% | 942 |
| EHTH@2006-10-13 | EHTH | 0.033% | -9.9% | 1824 |
| PCR@2004-01-02 | TPC | -0.030% | 9.0% | 2517 |
| EBIX@2004-01-02 | EBIX | 0.026% | -7.8% | 2517 |
| LAKE@2004-01-02 | LAKE | 0.025% | -7.6% | 379 |
| RNG@2013-09-27 | RNG | 0.025% | -7.4% | 1299 |
| CNS@2004-08-13 | CNS | -0.024% | 7.2% | 2517 |
| X@2004-01-02 | X | 0.023% | -7.1% | 2517 |
| CREE@2004-01-02 | WOLF | 0.022% | -6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00209 | 88.3% | -0.1849% | 5.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00187 | -84.5% | -0.1581% | 4.8% | yes |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00222 | 60.8% | -0.1352% | 4.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1321% | 4.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00143 | 91.1% | 0.1304% | -4.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00200 | 65.2% | -0.1302% | 4.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1289% | 3.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00147 | -86.4% | -0.1270% | 3.9% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00184 | -60.9% | -0.1117% | 3.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00168 | -64.1% | -0.1076% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.00 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **14,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
