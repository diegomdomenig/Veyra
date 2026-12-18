# r2_pm6_id_mom_term__beta

T-stat of the beta- and industry-adjusted intraday return, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 4.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | 0.06 |
| residual Sharpe after momentum and reversal | 0.56 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.23 |
| rank IC x 100 | 0.70 | 0.84 |
| IC t-stat | 4.57 | 3.96 |
| P&L t-stat, gross, unsmoothed | 1.51 | 0.20 |
| Sharpe, gross, best-net half-life | 0.57 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.56** | 0.66 | -0.01 | 0.81 |
| unsmoothed (h0) | 0.46 | 0.38 | 0.74 | -0.02 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.07 | 0.03 | -0.03 | -0.11 | 0.86 | 0.01 | 0.41 | 0.16 | -0.35 | -0.37 | -0.21 | -0.28 | 0.24 | 0.82 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.46 | 0.19% | 1.20% | 9.5% |
| 2 | 0.23 | 0.47 | 0.82% | 0.58% | 4.6% |
| 5 | 0.29 | 0.48 | 1.01% | 0.43% | 3.4% |
| 10 | 0.32 | 0.49 | 1.10% | 0.36% | 2.9% |
| 20 | 0.34 | 0.50 | 1.16% | 0.32% | 2.5% |
| 40 | 0.37 | 0.54 | 1.26% | 0.30% | 2.3% |
| 60 | 0.41 | 0.57 | 1.38% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.69 | 0.70 | 0.71 | 0.71 | 0.71 | 0.72 | 0.73 | 0.71 | 0.71 | 0.71 | 0.70 | 0.69 | 0.69 | 0.69 | 0.71 | 0.71 | 0.72 | 0.71 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.38 | 1.17 | 0.91 | 0.39 | 1.38 | 1.17 |
| 2013 | 0.51 | 1.41 | 1.16 | 1.06 | 0.40 | 1.41 | 1.16 |
| 2014 | 0.50 | 0.71 | 0.44 | 0.95 | 0.26 | 0.71 | 0.44 |
| 2015 | 1.70 | 1.51 | 1.36 | 1.60 | 1.24 | 1.51 | 1.36 |
| 2016 | 0.04 | -0.48 | -0.65 | -0.29 | -0.83 | -0.48 | -0.65 |
| 2017 | 0.62 | 1.07 | 0.86 | 1.10 | 0.57 | 1.07 | 0.86 |
| 2018 | 1.39 | 1.26 | 1.08 | 1.50 | 1.06 | 1.26 | 1.08 |
| 2019 | 0.19 | -0.65 | -0.79 | -0.56 | -0.95 | -0.65 | -0.79 |
| 2020 | 0.70 | 0.31 | 0.19 | -0.38 | -0.62 | 0.31 | 0.19 |
| 2021 | 0.75 | 0.47 | 0.33 | 0.25 | -0.17 | 0.47 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -53% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.93% against 1.92%).
- Against the market: long side 0.86% a year (Sharpe 0.47), short side 1.04% (Sharpe 0.62; positive = its names lagged the market); long share 45%. Raw: long 8.73%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.79% | 0.69 | 0.33 |
| mid | 50% | 0.96% | 0.64 | 0.34 |
| high | 9% | 0.17% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.049% | -2.6% | 525 |
| AMC@2013-12-18 | AMC | -0.041% | -2.1% | 1491 |
| TGH@2007-10-10 | TGH | 0.039% | 2.0% | 2517 |
| WLT@2004-01-02 | WLT | 0.037% | 1.9% | 670 |
| CVNA@2017-04-28 | CVNA | 0.036% | 1.9% | 903 |
| ENPH@2012-03-30 | ENPH | 0.036% | 1.9% | 989 |
| NVAX@2004-01-02 | NVAX | -0.035% | -1.8% | 985 |
| EHTH@2006-10-13 | EHTH | 0.032% | 1.7% | 1824 |
| MOXC@2016-11-15 | MOXC | -0.031% | -1.6% | 85 |
| IMMU@2004-01-02 |  | 0.030% | 1.6% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2717% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2547% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2095% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00207 | 95.2% | -0.1967% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00137 | 140.1% | 0.1914% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00128 | 146.0% | -0.1867% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00176 | 85.8% | -0.1513% | -0.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00192 | 74.3% | -0.1430% | -0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00189 | 69.2% | 0.1306% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00070 | 170.8% | -0.1190% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -74% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.62% against 1.64%).
- Against the market: long side 0.82% a year (Sharpe 0.44), short side 0.81% (Sharpe 0.44; positive = its names lagged the market); long share 50%. Raw: long 8.69%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.57% | 0.47 | 0.33 |
| mid | 60% | 0.98% | 0.67 | 0.33 |
| high | 6% | 0.09% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.037% | -2.3% | 525 |
| ENPH@2012-03-30 | ENPH | 0.034% | 2.1% | 989 |
| SCST@2004-01-02 | SAIA | 0.034% | 2.1% | 2517 |
| TGH@2007-10-10 | TGH | 0.033% | 2.0% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.032% | 2.0% | 903 |
| PCYC@2004-01-02 |  | 0.031% | 1.9% | 857 |
| CAND@2004-01-02 | ICON | 0.029% | 1.8% | 1469 |
| LL@2007-11-09 | LL | 0.028% | 1.7% | 2075 |
| SIG@2004-11-16 | SIG | 0.028% | 1.7% | 2517 |
| WOR@2004-01-02 | WOR | 0.027% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00155 | 171.6% | -0.2657% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00146 | 146.0% | -0.2137% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1775% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00101 | 140.1% | 0.1414% | 0.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00194 | 69.2% | 0.1339% | 0.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00172 | 74.3% | -0.1278% | -0.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00139 | 91.1% | -0.1270% | -0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00124 | 97.6% | -0.1215% | -0.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00144 | 83.0% | -0.1196% | -0.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00130 | 84.2% | -0.1090% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.75 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **4,566**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
