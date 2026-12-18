# r2_ma4_credit_leads_equity

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 3), close form (the catalogue's main).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 13% / 18% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.24 |
| residual Sharpe after momentum and reversal | 0.45 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.28 |
| rank IC x 100 | -0.04 | -0.10 |
| IC t-stat | -0.39 | -0.56 |
| P&L t-stat, gross, unsmoothed | -0.49 | -0.69 |
| Sharpe, gross, best-net half-life | 0.50 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.45** | 0.20 | -0.04 | 0.21 |
| unsmoothed (h0) | -0.16 | -0.10 | 0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.22 | 0.10 | -0.01 | 0.05 | -0.07 | 0.39 | 0.07 | 0.30 | 0.01 | -0.24 | -0.33 | -0.21 | -0.27 | 0.22 | 0.28 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.89 | -0.16 | -8.06% | 7.49% | 59.5% |
| 2 | -2.91 | 0.07 | -5.99% | 5.88% | 46.7% |
| 5 | -2.11 | 0.12 | -4.29% | 4.28% | 33.9% |
| 10 | -2.02 | -0.30 | -3.95% | 3.13% | 24.8% |
| 20 | -1.36 | -0.01 | -2.61% | 2.35% | 18.6% |
| 40 | -0.67 | 0.31 | -1.31% | 1.66% | 13.2% |
| 60 | -0.29 | 0.50 | -0.57% | 1.30% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | 0.14 | -0.07 | -0.08 | -0.20 | -0.07 | -0.03 | -0.03 | -0.10 | -0.17 | 0.01 | -0.01 | -0.08 | -0.04 | 0.00 | 0.00 | -0.03 | 0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | 0.01 | -1.52 | -1.08 | -7.08 | 0.01 | -1.52 |
| 2013 | 0.07 | -0.35 | -1.93 | 0.41 | -6.43 | -0.35 | -1.93 |
| 2014 | -0.39 | 1.11 | -0.53 | -0.97 | -7.69 | 1.11 | -0.53 |
| 2015 | 0.48 | 0.56 | -0.07 | 0.48 | -2.17 | 0.56 | -0.07 |
| 2016 | -0.65 | -0.97 | -1.71 | -1.21 | -4.35 | -0.97 | -1.71 |
| 2017 | -0.01 | 1.08 | 0.24 | 1.33 | -3.57 | 1.08 | 0.24 |
| 2018 | 0.33 | 0.55 | -0.56 | 1.04 | -3.89 | 0.55 | -0.56 |
| 2019 | -0.16 | 1.23 | 0.64 | -0.71 | -4.73 | 1.23 | 0.64 |
| 2020 | 0.03 | 1.31 | 0.96 | -0.46 | -2.58 | 1.31 | 0.96 |
| 2021 | 0.14 | 0.65 | -0.29 | 0.12 | -3.53 | 0.65 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 41% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.93% against 0.99%).
- Against the market: long side 0.99% a year (Sharpe 0.87), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.86%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.31% | 0.34 | 0.31 |
| mid | 13% | 0.13% | 0.14 | 0.33 |
| high | 55% | 0.54% | 0.47 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 8.3% | 2285 |
| CLNE@2007-05-25 | CLNE | -0.070% | -7.1% | 1136 |
| XENT@2014-07-24 | XENT | 0.054% | 5.5% | 1299 |
| CCXI@2012-02-08 | CCXI | -0.044% | -4.5% | 162 |
| RNG@2013-09-27 | RNG | 0.042% | 4.3% | 1299 |
| CARA@2014-01-31 | CARA | 0.040% | 4.1% | 1257 |
| ADPT@2014-06-25 | ADPT | -0.039% | -4.0% | 124 |
| APPY@2007-08-28 | RIOT | 0.038% | 3.9% | 251 |
| GPRO@2014-06-26 | GPRO | 0.037% | 3.8% | 926 |
| NVTA@2015-02-12 | NVTA | 0.036% | 3.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01848 | -41.2% | 0.7612% | 7.7% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.02405 | 22.5% | -0.5421% | -5.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00379 | 96.0% | -0.3633% | -3.7% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | -0.01379 | -25.4% | 0.3501% | 3.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00261 | 95.2% | -0.2487% | -2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00239 | 103.9% | 0.2484% | 2.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00367 | -62.9% | -0.2311% | -2.3% |  |
| 2021-02-04 | AMC@2013-12-18 | AMC | -0.01058 | -21.0% | 0.2218% | 2.3% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01141 | -19.1% | 0.2184% | 2.2% |  |
| 2021-02-03 | AMC@2013-12-18 | AMC | -0.01459 | 14.7% | -0.2145% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 110% of the gross P&L (11% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.21% against -0.31%).
- Against the market: long side 0.47% a year (Sharpe 0.37), short side -0.79% (Sharpe -0.61; positive = its names lagged the market); long share -151%. Raw: long 8.36%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 182% | -0.57% | -0.70 | 0.31 |
| mid | -0% | 0.00% | 0.00 | 0.33 |
| high | -82% | 0.26% | 0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | 0.038% | -12.2% | 1824 |
| COHR@2004-01-02 | COHR | 0.035% | -11.1% | 2517 |
| PFGC@2015-10-01 | PFGC | 0.032% | -10.2% | 942 |
| X@2004-01-02 | X | 0.030% | -9.5% | 2517 |
| EBIX@2004-01-02 | EBIX | 0.025% | -7.9% | 2517 |
| LAKE@2004-01-02 | LAKE | 0.024% | -7.6% | 379 |
| CREE@2004-01-02 | WOLF | 0.024% | -7.6% | 2517 |
| RNG@2013-09-27 | RNG | 0.024% | -7.5% | 1299 |
| ESPR@2013-06-26 | ESPR | 0.021% | -6.7% | 1446 |
| ENDP@2004-01-02 | ENDP | -0.021% | 6.6% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00167 | 134.8% | -0.2255% | 7.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00203 | 88.3% | -0.1790% | 5.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00165 | 95.2% | 0.1567% | -5.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00168 | 92.7% | -0.1555% | 4.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00184 | -84.5% | -0.1555% | 4.9% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00161 | -86.4% | -0.1387% | 4.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1286% | 4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00122 | 103.9% | 0.1272% | -4.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1181% | 3.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00126 | 91.1% | 0.1147% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.01 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **14,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
