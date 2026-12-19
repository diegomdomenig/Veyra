# r2_fq86_fscore__chg

Change checks only: sum of checks 3, 5, 6, 8 and 9 (ROA, leverage, current ratio, gross margin, asset turnover against 4 quarters earlier); missing 0.5, at least 3 computable (overlaps FU-C).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -260% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.08 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0034 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | -0.01 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | -0.01 |
| residual Sharpe after momentum and reversal | -0.11 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.01 |
| rank IC x 100 | 0.35 | 0.32 |
| IC t-stat | 4.08 | 3.25 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.04 |
| Sharpe, gross, best-net half-life | 0.15 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **-0.11** | 0.26 | -0.00 | 0.41 |
| unsmoothed (h0) | 0.07 | -0.31 | 0.28 | 0.01 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.19 | 0.02 | -0.01 | 0.03 | 0.58 | -0.01 | 0.49 | 0.05 | -0.32 | -0.37 | -0.23 | -0.39 | 0.44 | 0.57 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.07 | -0.57% | 0.45% | 3.6% |
| 2 | -0.32 | 0.04 | -0.56% | 0.39% | 3.1% |
| 5 | -0.30 | 0.05 | -0.53% | 0.36% | 2.9% |
| 10 | -0.29 | 0.05 | -0.51% | 0.35% | 2.7% |
| 20 | -0.27 | 0.05 | -0.48% | 0.33% | 2.6% |
| 40 | -0.20 | 0.11 | -0.36% | 0.30% | 2.4% |
| 60 | -0.14 | 0.15 | -0.26% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.34 | 0.32 | 0.32 | 0.31 | 0.31 | 0.29 | 0.30 | 0.29 | 0.27 | 0.27 | 0.26 | 0.25 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | -0.92 | -1.38 | -0.62 | -1.24 | -0.92 | -1.38 |
| 2013 | 0.07 | -0.54 | -1.04 | -0.77 | -1.41 | -0.54 | -1.04 |
| 2014 | 0.70 | 2.34 | 1.88 | 2.20 | 1.58 | 2.34 | 1.88 |
| 2015 | 0.81 | 1.07 | 0.81 | 0.96 | 0.63 | 1.07 | 0.81 |
| 2016 | -0.04 | -2.16 | -2.41 | -1.87 | -2.21 | -2.16 | -2.41 |
| 2017 | 0.65 | 0.48 | 0.16 | 0.87 | 0.44 | 0.48 | 0.16 |
| 2018 | 0.30 | 0.61 | 0.28 | -0.04 | -0.51 | 0.61 | 0.28 |
| 2019 | -0.23 | -0.59 | -0.90 | -1.14 | -1.56 | -0.59 | -0.90 |
| 2020 | 0.35 | 0.92 | 0.68 | 0.42 | 0.15 | 0.92 | 0.68 |
| 2021 | 0.56 | 0.55 | 0.30 | 0.85 | 0.47 | 0.55 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -260% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.42% against 0.28%).
- Against the market: long side 0.39% a year (Sharpe 0.26), short side -0.12% (Sharpe -0.11; positive = its names lagged the market); long share 143%. Raw: long 8.26%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | -0.15% | -0.18 | 0.31 |
| mid | 148% | 0.41% | 0.44 | 0.33 |
| high | 6% | 0.02% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.054% | -19.3% | 1255 |
| SPWRA@2008-09-30 | SPWR | 0.053% | 19.0% | 2331 |
| MU@2004-01-02 | MU | -0.049% | -17.7% | 2517 |
| X@2004-01-02 | X | -0.040% | -14.2% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.039% | 13.9% | 442 |
| AMD@2004-01-02 | AMD | 0.039% | 13.8% | 1532 |
| CROX@2006-02-08 | CROX | 0.037% | 13.2% | 2480 |
| OLN@2004-01-02 | OLN | -0.037% | -13.1% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.036% | 13.0% | 2469 |
| TSLA@2010-06-29 | TSLA | 0.035% | 12.6% | 2478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00208 | 95.2% | -0.1976% | -7.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00101 | 172.2% | -0.1738% | -6.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00206 | 68.6% | -0.1417% | -5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00161 | 87.7% | -0.1417% | -5.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00149 | -92.8% | 0.1385% | 5.0% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1349% | -4.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1292% | -4.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00174 | -72.0% | 0.1254% | 4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1249% | 4.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00132 | 91.1% | 0.1202% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -920% of the gross P&L (11% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.21% against 0.13%).
- Against the market: long side 0.18% a year (Sharpe 0.12), short side -0.06% (Sharpe -0.05; positive = its names lagged the market); long share 145%. Raw: long 8.05%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -86% | -0.11% | -0.14 | 0.31 |
| mid | 266% | 0.34% | 0.37 | 0.32 |
| high | -80% | -0.10% | -0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.051% | 39.7% | 2349 |
| TSLA@2010-06-29 | TSLA | 0.045% | 35.0% | 2420 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 33.8% | 2331 |
| MU@2004-01-02 | MU | -0.039% | -30.3% | 2517 |
| X@2004-01-02 | X | -0.037% | -29.0% | 2517 |
| PI@2016-07-21 | PI | -0.035% | -27.0% | 1103 |
| TROX@2012-06-18 | TROX | 0.035% | 26.9% | 1491 |
| CROX@2006-02-08 | CROX | 0.034% | 26.6% | 2417 |
| SOLR@2008-07-24 |  | 0.034% | 26.2% | 404 |
| LSCC@2004-01-02 | LSCC | 0.033% | 26.0% | 1828 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2882% | 22.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00222 | -92.8% | 0.2055% | 16.0% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1514% | 11.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00087 | 168.1% | 0.1470% | 11.5% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00294 | -48.6% | -0.1430% | -11.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00110 | 119.6% | -0.1320% | -10.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00144 | 91.1% | 0.1313% | 10.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00235 | -55.0% | 0.1292% | 10.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00134 | 95.2% | -0.1274% | -9.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00137 | 87.7% | -0.1201% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.58 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **82,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
