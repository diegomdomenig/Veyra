# r2_ow38_cost_basis_overhang__xlt_news

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt where its sign matches news.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 17% / 45% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.11 |
| residual Sharpe after momentum and reversal | 0.81 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.50 |
| rank IC x 100 | -0.06 | 0.09 |
| IC t-stat | -0.74 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.34 |
| Sharpe, gross, best-net half-life | 0.72 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.81** | 0.30 | -0.09 | 0.43 |
| unsmoothed (h0) | 0.11 | 0.54 | 0.14 | -0.38 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.24 | -0.03 | 0.08 | -0.04 | -0.26 | 0.56 | 0.14 | 0.16 | 0.31 | -0.36 | -0.31 | -0.18 | -0.20 | 0.12 | 0.54 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 0.11 | -3.72% | 3.77% | 29.9% |
| 2 | -0.59 | 0.14 | -1.57% | 1.68% | 13.3% |
| 5 | -0.33 | 0.19 | -0.86% | 1.08% | 8.6% |
| 10 | -0.10 | 0.31 | -0.25% | 0.76% | 6.0% |
| 20 | 0.16 | 0.49 | 0.38% | 0.53% | 4.2% |
| 40 | 0.35 | 0.64 | 0.80% | 0.41% | 3.2% |
| 60 | 0.44 | 0.72 | 0.96% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.07 | -0.09 | -0.05 | -0.04 | -0.06 | -0.02 | -0.02 | -0.01 | -0.02 | -0.02 | 0.03 | 0.07 | 0.08 | 0.09 | 0.09 | 0.14 | 0.09 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.15 | -0.44 | -1.25 | -3.18 | -0.15 | -0.44 |
| 2013 | -0.13 | 0.92 | 0.55 | 0.22 | -2.28 | 0.92 | 0.55 |
| 2014 | 0.12 | 1.56 | 1.23 | 2.17 | 0.35 | 1.56 | 1.23 |
| 2015 | -0.19 | 0.96 | 0.68 | -0.10 | -1.65 | 0.96 | 0.68 |
| 2016 | -0.25 | 0.33 | -0.01 | 0.23 | -1.57 | 0.33 | -0.01 |
| 2017 | -0.49 | 0.93 | 0.60 | -0.44 | -2.52 | 0.93 | 0.60 |
| 2018 | 0.17 | 0.62 | 0.31 | 0.22 | -1.77 | 0.62 | 0.31 |
| 2019 | -0.16 | 0.12 | -0.18 | -0.63 | -2.18 | 0.12 | -0.18 |
| 2020 | 0.36 | 0.10 | -0.12 | 0.03 | -0.87 | 0.10 | -0.12 |
| 2021 | 0.19 | 2.18 | 1.94 | 0.65 | -0.53 | 2.18 | 1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: -42% of the gross P&L (17% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.46% against 1.58%).
- Against the market: long side 0.82% a year (Sharpe 0.64), short side 0.76% (Sharpe 0.39; positive = its names lagged the market); long share 52%. Raw: long 8.68%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.39% | 0.35 | 0.36 |
| mid | 48% | 0.76% | 0.65 | 0.33 |
| high | 27% | 0.43% | 0.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.136% | 8.6% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.083% | 5.3% | 985 |
| CWEI@2004-01-02 |  | 0.073% | 4.6% | 1340 |
| KERX@2004-01-02 | KERX | 0.066% | 4.2% | 991 |
| CLVS@2011-11-16 | CLVS | 0.064% | 4.0% | 1562 |
| SM@2004-01-02 | SM | 0.061% | 3.9% | 2307 |
| CPE@2004-01-02 | CPE | 0.060% | 3.8% | 1426 |
| AVII@2004-01-02 | SRPT | 0.060% | 3.8% | 2328 |
| ARIA@2004-01-02 |  | 0.057% | 3.6% | 1257 |
| SVU@2004-01-02 |  | 0.056% | 3.5% | 1220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00472 | 199.7% | 0.9434% | 6.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00228 | 134.8% | 0.3073% | 2.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00249 | 108.0% | 0.2688% | 1.7% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00368 | 62.5% | 0.2303% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2267% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00233 | 95.2% | 0.2219% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00228 | 92.7% | 0.2116% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00187 | 112.2% | 0.2095% | 1.3% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00343 | 59.9% | -0.2056% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1986% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -356% of the gross P&L (20% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.12% against 0.30%).
- Against the market: long side 0.60% a year (Sharpe 0.41), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share 195%. Raw: long 8.48%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 156% | 0.47% | 0.36 | 0.35 |
| mid | -7% | -0.02% | -0.02 | 0.33 |
| high | -49% | -0.15% | -0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.087% | 28.7% | 1057 |
| GME@2004-01-02 | GME | 0.073% | 23.9% | 2285 |
| SM@2004-01-02 | SM | 0.071% | 23.3% | 2307 |
| SAGE@2014-07-18 | SAGE | 0.064% | 21.0% | 1118 |
| UAUA@2006-02-02 | UAL | -0.063% | -20.8% | 2517 |
| CVM@2004-01-02 | CVM | -0.060% | -19.9% | 588 |
| ENDP@2004-01-02 | ENDP | 0.060% | 19.7% | 1948 |
| SNCR@2006-06-15 | SNCR | 0.059% | 19.4% | 1602 |
| TRGP@2010-12-07 | TRGP | 0.058% | 19.2% | 2030 |
| ADS@2004-01-02 | ADS | 0.057% | 18.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00364 | 199.7% | 0.7265% | 23.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00313 | 145.0% | -0.4531% | -14.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00340 | 108.0% | 0.3677% | 12.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00315 | 112.2% | 0.3537% | 11.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00265 | 130.4% | -0.3453% | -11.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00340 | 95.2% | 0.3237% | 10.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00298 | 103.9% | -0.3093% | -10.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00347 | 87.7% | 0.3045% | 10.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00357 | 73.9% | 0.2634% | 8.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00266 | -89.9% | -0.2391% | -7.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.10 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **37,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
