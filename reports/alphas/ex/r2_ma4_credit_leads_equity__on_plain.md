# r2_ma4_credit_leads_equity__on_plain

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: open form without the orthogonalisation: Bw(CRD) x the overnight credit shock of t.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -2.39 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 15.4% |
| cost-model cost a year | 5.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.44 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.44 |
| residual Sharpe after momentum and reversal | 0.40 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.44 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 0.69 | 0.48 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.45 |
| Sharpe, gross, best-net half-life | 0.48 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.40** | 0.21 | -0.03 | 0.22 |
| unsmoothed (h0) | 0.40 | 0.44 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.21 | 0.10 | 0.00 | 0.05 | -0.06 | 0.41 | 0.07 | 0.28 | 0.04 | -0.24 | -0.29 | -0.22 | -0.26 | 0.21 | 0.27 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.45 | 0.40 | -11.83% | 12.39% | 98.3% |
| 2 | -4.12 | -0.14 | -9.11% | 8.57% | 68.0% |
| 5 | -3.37 | -0.36 | -7.21% | 6.23% | 49.4% |
| 10 | -2.14 | 0.02 | -4.45% | 4.24% | 33.6% |
| 20 | -1.59 | 0.16 | -3.30% | 3.38% | 26.8% |
| 40 | -0.89 | 0.37 | -1.82% | 2.33% | 18.5% |
| 60 | -0.59 | 0.48 | -1.21% | 1.94% | 15.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.07 | -0.12 | 0.02 | 0.08 | -0.03 | -0.17 | -0.06 | 0.05 | -0.08 | 0.14 | 0.10 | -0.04 | 0.03 | 0.14 | -0.04 | -0.04 | 0.20 | 0.02 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.31 | -2.38 | 0.75 | -7.46 | -0.31 | -2.38 |
| 2013 | -0.17 | -0.88 | -2.46 | -0.84 | -10.85 | -0.88 | -2.46 |
| 2014 | 0.43 | 1.85 | 0.46 | 1.80 | -7.31 | 1.85 | 0.46 |
| 2015 | 0.33 | 2.00 | 1.16 | 0.68 | -4.04 | 2.00 | 1.16 |
| 2016 | -0.15 | -0.18 | -1.03 | -0.09 | -4.92 | -0.18 | -1.03 |
| 2017 | -0.54 | -2.03 | -4.19 | -0.86 | -9.32 | -2.03 | -4.19 |
| 2018 | 0.27 | 1.65 | 0.86 | 0.61 | -6.75 | 1.65 | 0.86 |
| 2019 | -0.09 | 1.31 | 0.59 | -0.14 | -6.83 | 1.31 | 0.59 |
| 2020 | 0.62 | 1.12 | 0.69 | 1.00 | -2.76 | 1.12 | 0.69 |
| 2021 | -0.01 | -0.21 | -1.93 | 0.55 | -4.65 | -0.21 | -1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.01% against 0.98%).
- Against the market: long side 1.29% a year (Sharpe 1.07), short side -0.30% (Sharpe -0.22; positive = its names lagged the market); long share 131%. Raw: long 9.15%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.31 |
| mid | 55% | 0.54% | 0.55 | 0.33 |
| high | 43% | 0.42% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTEN@2004-01-02 | PTEN | 0.078% | 8.0% | 2096 |
| NVAX@2004-01-02 | NVAX | -0.055% | -5.6% | 985 |
| DVAX@2004-02-19 | DVAX | -0.054% | -5.5% | 1009 |
| CEMP@2012-02-03 | CEMP | 0.051% | 5.2% | 167 |
| ZONA@2004-01-02 | RPRX | -0.050% | -5.1% | 674 |
| PTIE@2004-01-02 | SAVA | 0.039% | 4.0% | 212 |
| WLL@2004-01-02 | WLL | -0.038% | -3.9% | 2077 |
| AR@2013-10-10 | AR | 0.037% | 3.8% | 1150 |
| GTE@2008-04-08 | GTE | -0.036% | -3.7% | 466 |
| ELNK@2004-01-02 |  | 0.036% | 3.7% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-02 | PTEN@2004-01-02 | PTEN | 0.08611 | 5.0% | 0.4343% | 4.4% |  |
| 2021-12-14 | NET@2019-09-13 | NET | 0.04374 | -9.0% | -0.3930% | -4.0% |  |
| 2021-12-07 | DDOG@2019-09-19 | DDOG | 0.03264 | 9.7% | 0.3154% | 3.2% |  |
| 2021-12-07 | NET@2019-09-13 | NET | 0.04973 | 5.8% | 0.2882% | 2.9% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.00733 | 37.5% | -0.2749% | -2.8% |  |
| 2017-08-03 | DVAX@2004-02-19 | DVAX | -0.04527 | 5.9% | -0.2680% | -2.7% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01157 | 23.1% | 0.2672% | 2.7% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01354 | -19.7% | 0.2668% | 2.7% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.02246 | 11.2% | -0.2511% | -2.6% |  |
| 2020-03-03 | NVAX@2004-01-02 | NVAX | -0.02408 | -10.3% | 0.2484% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 2% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.81% against 0.81%).
- Against the market: long side 1.06% a year (Sharpe 0.81), short side -0.25% (Sharpe -0.19; positive = its names lagged the market); long share 131%. Raw: long 8.92%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.16% | -0.19 | 0.31 |
| mid | 21% | 0.17% | 0.18 | 0.33 |
| high | 99% | 0.80% | 0.66 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.053% | -6.6% | 1257 |
| HP@2004-01-02 | HP | 0.045% | 5.6% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.040% | 5.0% | 985 |
| PFGC@2015-10-01 | PFGC | -0.036% | -4.5% | 942 |
| RRR@2016-04-27 | RRR | -0.033% | -4.1% | 858 |
| UAUA@2006-02-02 | UAL | 0.031% | 3.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.030% | 3.8% | 2517 |
| MHO@2004-01-02 | MHO | 0.030% | 3.8% | 2517 |
| TEX@2004-01-02 | TEX | 0.029% | 3.6% | 2517 |
| FFBC@2004-01-02 | FFBC | -0.029% | -3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00188 | 88.3% | 0.1659% | 2.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00183 | -84.5% | 0.1550% | 1.9% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1396% | -1.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00159 | -86.4% | -0.1369% | -1.7% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00074 | 171.6% | -0.1273% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00120 | 103.9% | 0.1251% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00106 | 112.2% | 0.1189% | 1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00121 | 91.1% | 0.1106% | 1.4% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00174 | -60.9% | 0.1062% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00109 | 95.2% | 0.1034% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.18 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **15,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
