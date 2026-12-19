# r2_fq89_believable_earnings_composite__ctrl_spec

Control (component, FQ15a minimal): -(share of quarters with a restructuring or impairment charge above 0.1% of assets) x min(charges / average assets, 0.3), 12 quarters; ex-financials.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.05 |
| residual Sharpe after momentum and reversal | 0.17 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.10 |
| rank IC x 100 | 0.27 | 0.14 |
| IC t-stat | 2.92 | 1.31 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.16 |
| Sharpe, gross, best-net half-life | 0.33 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.17** | 0.20 | 0.00 | 0.23 |
| unsmoothed (h0) | 0.27 | 0.09 | 0.23 | 0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.29 | 0.05 | -0.03 | 0.05 | 0.43 | -0.00 | 0.54 | -0.02 | -0.37 | -0.43 | -0.41 | -0.46 | 0.43 | 0.60 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.27 | 0.03% | 0.27% | 2.2% |
| 2 | 0.02 | 0.27 | 0.04% | 0.26% | 2.0% |
| 5 | 0.02 | 0.27 | 0.03% | 0.25% | 2.0% |
| 10 | 0.02 | 0.27 | 0.05% | 0.25% | 2.0% |
| 20 | 0.04 | 0.29 | 0.07% | 0.25% | 2.0% |
| 40 | 0.06 | 0.31 | 0.12% | 0.24% | 1.9% |
| 60 | 0.07 | 0.33 | 0.14% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.25 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.67 | -1.15 | -0.83 | -1.32 | -0.67 | -1.15 |
| 2013 | 0.09 | -0.82 | -1.24 | -1.12 | -1.57 | -0.82 | -1.24 |
| 2014 | 0.23 | 0.71 | 0.33 | 0.88 | 0.50 | 0.71 | 0.33 |
| 2015 | 0.69 | 1.93 | 1.62 | 1.91 | 1.61 | 1.93 | 1.62 |
| 2016 | -0.28 | -1.52 | -1.80 | -1.57 | -1.86 | -1.52 | -1.80 |
| 2017 | 0.53 | 1.83 | 1.52 | 1.72 | 1.41 | 1.83 | 1.52 |
| 2018 | 0.52 | 1.80 | 1.50 | 1.67 | 1.36 | 1.80 | 1.50 |
| 2019 | 0.16 | 0.37 | 0.09 | 0.38 | 0.10 | 0.37 | 0.09 |
| 2020 | 0.59 | 1.14 | 0.95 | 1.11 | 0.92 | 1.14 | 0.95 |
| 2021 | 0.04 | -1.05 | -1.22 | -1.11 | -1.29 | -1.05 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -84% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.68% against 0.63%).
- Against the market: long side 0.61% a year (Sharpe 0.50), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.49%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.35% | 0.41 | 0.31 |
| mid | 25% | 0.16% | 0.16 | 0.32 |
| high | 20% | 0.13% | 0.14 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.056% | 8.9% | 2478 |
| SPWRA@2008-09-30 | SPWR | -0.050% | -8.0% | 2331 |
| SGMS@2004-01-02 | SGMS | -0.047% | -7.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.047% | 7.4% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.045% | -7.2% | 989 |
| UNFI@2004-01-02 | UNFI | -0.043% | -6.8% | 2517 |
| MU@2004-01-02 | MU | 0.039% | 6.2% | 2517 |
| GME@2004-01-02 | GME | -0.039% | -6.2% | 2285 |
| TDW@2004-01-02 | TDW | 0.039% | 6.1% | 1465 |
| BOOT@2014-10-30 | BOOT | 0.037% | 5.9% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00188 | 112.4% | -0.2116% | -3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00185 | 95.2% | -0.1761% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00057 | 230.9% | 0.1313% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1311% | -2.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00203 | 61.9% | -0.1254% | -2.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00152 | 81.4% | -0.1233% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00140 | 87.7% | -0.1224% | -1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1188% | 1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00125 | 92.8% | -0.1163% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00067 | 170.8% | 0.1139% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -92% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.59% against 0.55%).
- Against the market: long side 0.62% a year (Sharpe 0.49), short side -0.09% (Sharpe -0.07; positive = its names lagged the market); long share 116%. Raw: long 8.50%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.31% | 0.36 | 0.31 |
| mid | 27% | 0.15% | 0.16 | 0.32 |
| high | 17% | 0.09% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.056% | 10.2% | 2478 |
| SPWRA@2008-09-30 | SPWR | -0.050% | -9.1% | 2331 |
| SGMS@2004-01-02 | SGMS | -0.048% | -8.7% | 2517 |
| GME@2004-01-02 | GME | -0.047% | -8.5% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.046% | 8.4% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.044% | -8.0% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.041% | -7.3% | 989 |
| AMHC@2004-01-02 | TVTY | -0.038% | -7.0% | 2466 |
| MU@2004-01-02 | MU | 0.038% | 6.9% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.037% | 6.7% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00202 | 95.2% | -0.1926% | -3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00171 | 112.4% | -0.1921% | -3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1483% | 2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1335% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1278% | 2.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00148 | 83.0% | -0.1230% | -2.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00129 | 92.8% | -0.1197% | -2.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00136 | 87.7% | -0.1190% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00070 | 168.1% | 0.1175% | 2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00113 | 103.9% | -0.1173% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.29 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **89,119**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
