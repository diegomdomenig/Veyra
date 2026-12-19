# r2_fq88_qmj_legs__ctrl_iss

Control (PAY component): -equity issued (TTM) / market cap.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.64** |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.53 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.54 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 235% / 15% / 73% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / -1.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.64 | -0.52 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.65 | -0.52 |
| residual Sharpe after momentum and reversal | -0.53 | -0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.54 | -0.43 |
| rank IC x 100 | 0.06 | 0.01 |
| IC t-stat | 0.63 | 0.16 |
| P&L t-stat, gross, unsmoothed | -1.98 | -1.59 |
| Sharpe, gross, best-net half-life | -0.64 | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.97 | -0.82 |
| best-net half-life | 10 | 0 |
| style R² | 0.24 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.64 | **-0.53** | -0.11 | -0.01 | 0.10 |
| unsmoothed (h0) | -0.65 | -0.54 | -0.10 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.06 | -0.23 | 0.07 | -0.06 | -0.11 | -0.31 | 0.03 | -0.28 | 0.08 | 0.23 | 0.28 | 0.32 | 0.31 | -0.19 | 0.24 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.65 | -1.60% | 0.32% | 2.6% |
| 2 | -0.99 | -0.64 | -1.57% | 0.29% | 2.3% |
| 5 | -0.97 | -0.64 | -1.55% | 0.28% | 2.2% |
| 10 | -0.97 | -0.64 | -1.53% | 0.27% | 2.2% |
| 20 | -0.99 | -0.66 | -1.55% | 0.27% | 2.1% |
| 40 | -1.02 | -0.70 | -1.59% | 0.26% | 2.0% |
| 60 | -1.03 | -0.70 | -1.58% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.07 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -1.00 | -1.45 | -0.80 | -1.27 | -1.00 | -1.45 |
| 2013 | -0.29 | -1.76 | -2.22 | -2.02 | -2.51 | -1.76 | -2.22 |
| 2014 | 0.41 | -0.95 | -1.26 | -0.56 | -0.90 | -0.95 | -1.26 |
| 2015 | 0.16 | -1.66 | -2.01 | -1.68 | -2.05 | -1.66 | -2.01 |
| 2016 | -0.09 | 0.25 | -0.09 | 0.24 | -0.12 | 0.25 | -0.09 |
| 2017 | -0.23 | -0.85 | -1.24 | -0.63 | -1.05 | -0.85 | -1.24 |
| 2018 | 0.23 | 0.39 | 0.05 | 0.12 | -0.25 | 0.39 | 0.05 |
| 2019 | 0.38 | -0.67 | -1.01 | -0.72 | -1.09 | -0.67 | -1.01 |
| 2020 | 0.42 | -0.89 | -1.17 | -1.15 | -1.47 | -0.89 | -1.17 |
| 2021 | -0.16 | -0.05 | -0.33 | -0.03 | -0.34 | -0.05 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.64

- Top 1% of name-days: 235% of the gross P&L (15% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -0.81% against -1.01%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -1.03% (Sharpe -0.50; positive = its names lagged the market); long share -1%. Raw: long 7.88%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.16% | -0.19 | 0.30 |
| mid | 75% | -0.75% | -0.75 | 0.33 |
| high | 9% | -0.09% | -0.11 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.089% | 8.9% | 2480 |
| NVAX@2004-01-02 | NVAX | -0.075% | 7.4% | 985 |
| NBIX@2004-01-02 | NBIX | -0.074% | 7.4% | 2454 |
| LAD@2004-01-02 | LAD | -0.073% | 7.3% | 2479 |
| ACAD@2004-05-27 | ACAD | -0.073% | 7.3% | 2245 |
| ALGN@2004-01-02 | ALGN | -0.073% | 7.2% | 2517 |
| CDN@2004-01-02 | CDNS | -0.072% | 7.2% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.070% | 6.9% | 2473 |
| ICPT@2012-10-11 | ICPT | -0.067% | 6.6% | 2014 |
| ILMN@2004-01-02 | ILMN | -0.066% | 6.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00214 | 281.1% | -0.6024% | 6.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00199 | 295.4% | -0.5877% | 5.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00182 | 230.9% | -0.4198% | 4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00250 | 121.7% | -0.3036% | 3.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00240 | 91.1% | -0.2183% | 2.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00281 | -75.9% | 0.2136% | -2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00244 | 87.3% | -0.2129% | 2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00162 | 130.0% | -0.2101% | 2.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00239 | 80.4% | -0.1921% | 1.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00264 | 72.5% | -0.1914% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.65

- Top 1% of name-days: 249% of the gross P&L (15% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -0.84% against -1.03%).
- Against the market: long side -0.05% a year (Sharpe -0.04), short side -0.98% (Sharpe -0.46; positive = its names lagged the market); long share 5%. Raw: long 7.83%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.13% | -0.15 | 0.30 |
| mid | 80% | -0.82% | -0.81 | 0.33 |
| high | 8% | -0.08% | -0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | -0.091% | 8.9% | 2479 |
| NVAX@2004-01-02 | NVAX | -0.089% | 8.6% | 985 |
| ACAD@2004-05-27 | ACAD | -0.080% | 7.7% | 2244 |
| NBIX@2004-01-02 | NBIX | -0.077% | 7.5% | 2454 |
| ALGN@2004-01-02 | ALGN | -0.075% | 7.3% | 2517 |
| LAD@2004-01-02 | LAD | -0.074% | 7.2% | 2479 |
| CDN@2004-01-02 | CDNS | -0.072% | 7.0% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.070% | 6.8% | 2473 |
| ICPT@2012-10-11 | ICPT | -0.069% | 6.7% | 2013 |
| ILMN@2004-01-02 | ILMN | -0.069% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00209 | 295.4% | -0.6182% | 6.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00216 | 281.1% | -0.6075% | 5.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00185 | 230.9% | -0.4275% | 4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00243 | 121.7% | -0.2952% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00179 | 130.0% | -0.2324% | 2.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00238 | 91.1% | -0.2172% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00247 | 87.3% | -0.2156% | 2.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00274 | -75.9% | 0.2081% | -2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00266 | 72.5% | -0.1930% | 1.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00234 | 80.4% | -0.1880% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **86,403**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
