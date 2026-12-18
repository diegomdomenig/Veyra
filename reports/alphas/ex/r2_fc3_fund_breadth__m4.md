# r2_fc3_fund_breadth__m4

Mean breadth score of the last four quarters (at least 3; FC3 d).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.59 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0064 / 5.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.23 |
| residual Sharpe after momentum and reversal | 0.15 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.29 |
| rank IC x 100 | 0.63 | 0.73 |
| IC t-stat | 5.59 | 5.38 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.72 |
| Sharpe, gross, best-net half-life | 0.39 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.15** | 0.25 | 0.03 | 0.35 |
| unsmoothed (h0) | 0.36 | 0.08 | 0.34 | 0.03 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.08 | 0.05 | -0.01 | 0.02 | 0.52 | -0.07 | 0.44 | 0.08 | -0.30 | -0.29 | -0.11 | -0.22 | 0.51 | 0.52 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.36 | 0.14% | 0.40% | 3.1% |
| 2 | 0.04 | 0.32 | 0.09% | 0.34% | 2.7% |
| 5 | 0.03 | 0.30 | 0.07% | 0.31% | 2.5% |
| 10 | 0.03 | 0.29 | 0.06% | 0.30% | 2.4% |
| 20 | 0.03 | 0.30 | 0.07% | 0.29% | 2.3% |
| 40 | 0.07 | 0.34 | 0.14% | 0.28% | 2.2% |
| 60 | 0.12 | 0.39 | 0.23% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.61 | 0.59 | 0.58 | 0.57 | 0.56 | 0.56 | 0.55 | 0.54 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.52 | 0.51 | 0.52 | 0.50 | 0.50 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 0.15 | -0.19 | 0.67 | 0.28 | 0.15 | -0.19 |
| 2013 | 0.39 | 0.29 | -0.11 | 0.75 | 0.29 | 0.29 | -0.11 |
| 2014 | 0.61 | 1.46 | 1.02 | 1.52 | 1.00 | 1.46 | 1.02 |
| 2015 | 1.33 | 1.80 | 1.50 | 1.63 | 1.31 | 1.80 | 1.50 |
| 2016 | 0.05 | -1.59 | -1.82 | -1.60 | -1.87 | -1.59 | -1.82 |
| 2017 | 1.41 | 1.25 | 1.02 | 1.66 | 1.38 | 1.25 | 1.02 |
| 2018 | 0.54 | 0.85 | 0.58 | 0.27 | -0.07 | 0.85 | 0.58 |
| 2019 | -0.16 | -1.09 | -1.43 | -1.17 | -1.54 | -1.09 | -1.43 |
| 2020 | 0.17 | -0.05 | -0.28 | -0.44 | -0.64 | -0.05 | -0.28 |
| 2021 | 1.09 | 1.34 | 1.12 | 1.63 | 1.35 | 1.34 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -94% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.83% against 0.75%).
- Against the market: long side 0.65% a year (Sharpe 0.43), short side 0.10% (Sharpe 0.09; positive = its names lagged the market); long share 86%. Raw: long 8.52%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.31 |
| mid | 105% | 0.79% | 0.85 | 0.33 |
| high | -5% | -0.04% | -0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.054% | 7.2% | 2331 |
| AMC@2013-12-18 | AMC | -0.050% | -6.7% | 1329 |
| STRP@2013-08-01 |  | -0.047% | -6.2% | 565 |
| HZNP@2011-07-28 | HZNP | 0.046% | 6.1% | 2008 |
| ENPH@2012-03-30 | ENPH | 0.044% | 5.8% | 989 |
| DXCM@2005-04-14 | DXCM | 0.040% | 5.3% | 2432 |
| GME@2004-01-02 | GME | -0.039% | -5.2% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.038% | 5.1% | 442 |
| WTW@2004-01-02 | WW | 0.037% | 4.8% | 2411 |
| CROX@2006-02-08 | CROX | 0.036% | 4.8% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00153 | 151.2% | -0.2309% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00159 | 130.0% | 0.2065% | 2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00199 | -92.8% | 0.1842% | 2.4% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00153 | 112.2% | -0.1713% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00178 | 95.2% | -0.1693% | -2.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00242 | 68.6% | -0.1662% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00130 | 114.4% | 0.1483% | 2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00159 | 91.1% | 0.1446% | 1.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00134 | 103.9% | -0.1396% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1390% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -157% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.82% against 0.79%).
- Against the market: long side 0.62% a year (Sharpe 0.39), short side 0.15% (Sharpe 0.13; positive = its names lagged the market); long share 81%. Raw: long 8.50%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.02% | -0.02 | 0.31 |
| mid | 105% | 0.82% | 0.86 | 0.33 |
| high | -2% | -0.02% | -0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.053% | 6.8% | 2331 |
| GME@2004-01-02 | GME | -0.046% | -5.8% | 2285 |
| WTW@2004-01-02 | WW | 0.045% | 5.8% | 2411 |
| HZNP@2011-07-28 | HZNP | 0.040% | 5.1% | 2008 |
| ANGI@2011-11-17 | ANGI | -0.040% | -5.1% | 1892 |
| STRP@2013-08-01 |  | -0.040% | -5.1% | 565 |
| DXCM@2005-04-14 | DXCM | 0.039% | 4.9% | 2432 |
| AMC@2013-12-18 | AMC | -0.038% | -4.8% | 1127 |
| ENPH@2012-03-30 | ENPH | 0.036% | 4.6% | 989 |
| NVCR@2015-10-02 | NVCR | 0.036% | 4.6% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00153 | 130.0% | 0.1994% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 230.9% | 0.1946% | 2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1804% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00188 | -92.8% | 0.1744% | 2.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00145 | 114.4% | 0.1656% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00153 | 97.6% | -0.1494% | -1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1437% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00128 | 112.2% | -0.1436% | -1.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00151 | 91.1% | 0.1375% | 1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00119 | 103.9% | -0.1235% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.75 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **20,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
