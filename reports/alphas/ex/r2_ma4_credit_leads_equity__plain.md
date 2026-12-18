# r2_ma4_credit_leads_equity__plain

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: plain IMP(CRD; 3), not orthogonal to the stock's own move (benchmark).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 13% / 20% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.23 |
| residual Sharpe after momentum and reversal | 0.46 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.26 |
| rank IC x 100 | -0.05 | -0.11 |
| IC t-stat | -0.43 | -0.57 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.65 |
| Sharpe, gross, best-net half-life | 0.49 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.46** | 0.21 | -0.06 | 0.25 |
| unsmoothed (h0) | -0.14 | -0.06 | 0.02 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.24 | 0.11 | -0.01 | 0.05 | -0.08 | 0.42 | 0.10 | 0.29 | 0.03 | -0.24 | -0.34 | -0.22 | -0.28 | 0.21 | 0.31 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.59 | -0.14 | -7.69% | 7.16% | 56.9% |
| 2 | -2.72 | 0.03 | -5.71% | 5.52% | 43.8% |
| 5 | -2.04 | 0.03 | -4.26% | 4.06% | 32.2% |
| 10 | -2.00 | -0.35 | -3.98% | 3.04% | 24.1% |
| 20 | -1.45 | -0.13 | -2.84% | 2.34% | 18.5% |
| 40 | -0.65 | 0.31 | -1.29% | 1.66% | 13.2% |
| 60 | -0.29 | 0.49 | -0.58% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | 0.12 | -0.08 | -0.09 | -0.20 | -0.06 | -0.02 | -0.02 | -0.10 | -0.16 | 0.01 | -0.00 | -0.08 | -0.04 | 0.00 | 0.01 | -0.03 | 0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.06 | -1.47 | -1.01 | -6.85 | 0.06 | -1.47 |
| 2013 | 0.07 | -0.40 | -2.02 | 0.28 | -6.40 | -0.40 | -2.02 |
| 2014 | -0.38 | 0.75 | -0.89 | -0.88 | -7.34 | 0.75 | -0.89 |
| 2015 | 0.48 | 0.78 | 0.20 | 0.42 | -1.98 | 0.78 | 0.20 |
| 2016 | -0.68 | -0.84 | -1.59 | -1.16 | -4.03 | -0.84 | -1.59 |
| 2017 | -0.02 | 0.99 | 0.15 | 1.33 | -3.43 | 0.99 | 0.15 |
| 2018 | 0.32 | 0.61 | -0.50 | 1.02 | -3.67 | 0.61 | -0.50 |
| 2019 | -0.16 | 1.13 | 0.56 | -0.65 | -4.33 | 1.13 | 0.56 |
| 2020 | 0.05 | 1.17 | 0.84 | -0.22 | -2.06 | 1.17 | 0.84 |
| 2021 | 0.09 | 0.56 | -0.42 | -0.04 | -3.49 | 0.56 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 30% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.91% against 0.97%).
- Against the market: long side 1.02% a year (Sharpe 0.90), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 106%. Raw: long 8.89%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.32% | 0.35 | 0.31 |
| mid | 16% | 0.16% | 0.16 | 0.33 |
| high | 51% | 0.49% | 0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.114% | 11.8% | 2285 |
| CLNE@2007-05-25 | CLNE | -0.078% | -8.1% | 1136 |
| XENT@2014-07-24 | XENT | 0.049% | 5.1% | 1299 |
| RNG@2013-09-27 | RNG | 0.042% | 4.3% | 1299 |
| CCXI@2012-02-08 | CCXI | -0.041% | -4.2% | 165 |
| ADPT@2014-06-25 | ADPT | -0.037% | -3.8% | 124 |
| CARA@2014-01-31 | CARA | 0.036% | 3.8% | 1257 |
| NVTA@2015-02-12 | NVTA | 0.036% | 3.7% | 501 |
| GPRO@2014-06-26 | GPRO | 0.036% | 3.7% | 926 |
| LSCC@2004-01-02 | LSCC | 0.034% | 3.5% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.02493 | 22.5% | -0.5619% | -5.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01145 | -41.2% | 0.4717% | 4.9% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | -0.01380 | -25.4% | 0.3503% | 3.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00347 | 96.0% | -0.3333% | -3.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00292 | 103.9% | 0.3032% | 3.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00359 | -62.9% | -0.2261% | -2.3% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01142 | -19.1% | 0.2186% | 2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00221 | 95.2% | -0.2108% | -2.2% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00550 | 37.8% | -0.2078% | -2.1% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.01818 | -11.1% | 0.2025% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.18% against -0.28%).
- Against the market: long side 0.51% a year (Sharpe 0.39), short side -0.79% (Sharpe -0.61; positive = its names lagged the market); long share -180%. Raw: long 8.38%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 194% | -0.54% | -0.65 | 0.31 |
| mid | -11% | 0.03% | 0.03 | 0.33 |
| high | -83% | 0.23% | 0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | 0.036% | -13.1% | 1824 |
| COHR@2004-01-02 | COHR | 0.034% | -12.4% | 2517 |
| X@2004-01-02 | X | 0.034% | -12.3% | 2517 |
| PFGC@2015-10-01 | PFGC | 0.032% | -11.8% | 942 |
| NVAX@2004-01-02 | NVAX | -0.031% | 11.3% | 985 |
| EBIX@2004-01-02 | EBIX | 0.026% | -9.4% | 2517 |
| RNG@2013-09-27 | RNG | 0.024% | -8.7% | 1299 |
| LAKE@2004-01-02 | LAKE | 0.023% | -8.3% | 379 |
| CREE@2004-01-02 | WOLF | 0.022% | -8.1% | 2517 |
| CLR@2007-05-15 | CLR | 0.022% | -7.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00188 | 88.3% | -0.1659% | 6.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00183 | -84.5% | -0.1550% | 5.6% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1396% | 5.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00159 | -86.4% | -0.1369% | 5.0% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00074 | 171.6% | -0.1273% | 4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00120 | 103.9% | 0.1251% | -4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1189% | 4.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00121 | 91.1% | 0.1106% | -4.0% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00174 | -60.9% | -0.1062% | 3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00109 | 95.2% | 0.1034% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **14,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
