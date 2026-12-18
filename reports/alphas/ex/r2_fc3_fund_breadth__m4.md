# r2_fc3_fund_breadth__m4

Mean breadth score of the last four quarters (at least 3; FC3 d).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.62 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0065 / 5.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.24 |
| residual Sharpe after momentum and reversal | 0.15 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.28 |
| rank IC x 100 | 0.64 | 0.73 |
| IC t-stat | 5.62 | 5.41 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.75 |
| Sharpe, gross, best-net half-life | 0.39 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.15** | 0.25 | 0.03 | 0.35 |
| unsmoothed (h0) | 0.37 | 0.09 | 0.34 | 0.03 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.08 | 0.05 | -0.01 | 0.02 | 0.52 | -0.07 | 0.44 | 0.08 | -0.30 | -0.29 | -0.11 | -0.22 | 0.51 | 0.52 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.37 | 0.17% | 0.40% | 3.1% |
| 2 | 0.05 | 0.33 | 0.11% | 0.34% | 2.7% |
| 5 | 0.04 | 0.31 | 0.09% | 0.31% | 2.5% |
| 10 | 0.03 | 0.30 | 0.07% | 0.30% | 2.4% |
| 20 | 0.04 | 0.31 | 0.09% | 0.29% | 2.3% |
| 40 | 0.08 | 0.35 | 0.16% | 0.28% | 2.2% |
| 60 | 0.12 | 0.39 | 0.23% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.61 | 0.59 | 0.59 | 0.57 | 0.57 | 0.56 | 0.56 | 0.55 | 0.54 | 0.55 | 0.54 | 0.54 | 0.53 | 0.52 | 0.52 | 0.52 | 0.51 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.92 | 0.08 | -0.25 | 0.68 | 0.29 | 0.08 | -0.25 |
| 2013 | 0.37 | 0.30 | -0.10 | 0.70 | 0.23 | 0.30 | -0.10 |
| 2014 | 0.62 | 1.50 | 1.07 | 1.48 | 0.95 | 1.50 | 1.07 |
| 2015 | 1.33 | 1.79 | 1.49 | 1.64 | 1.32 | 1.79 | 1.49 |
| 2016 | 0.06 | -1.57 | -1.80 | -1.61 | -1.88 | -1.57 | -1.80 |
| 2017 | 1.43 | 1.29 | 1.07 | 1.76 | 1.49 | 1.29 | 1.07 |
| 2018 | 0.57 | 0.90 | 0.63 | 0.37 | 0.02 | 0.90 | 0.63 |
| 2019 | -0.18 | -1.14 | -1.48 | -1.21 | -1.57 | -1.14 | -1.48 |
| 2020 | 0.17 | -0.04 | -0.27 | -0.44 | -0.65 | -0.04 | -0.27 |
| 2021 | 1.10 | 1.31 | 1.09 | 1.66 | 1.38 | 1.31 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -99% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.82% against 0.75%).
- Against the market: long side 0.63% a year (Sharpe 0.42), short side 0.12% (Sharpe 0.10; positive = its names lagged the market); long share 84%. Raw: long 8.50%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.02% | -0.02 | 0.31 |
| mid | 105% | 0.79% | 0.84 | 0.33 |
| high | -2% | -0.01% | -0.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.055% | 7.2% | 2331 |
| AMC@2013-12-18 | AMC | -0.050% | -6.7% | 1329 |
| STRP@2013-08-01 |  | -0.047% | -6.2% | 565 |
| HZNP@2011-07-28 | HZNP | 0.046% | 6.1% | 2008 |
| ENPH@2012-03-30 | ENPH | 0.044% | 5.8% | 989 |
| ANGI@2011-11-17 | ANGI | -0.042% | -5.5% | 1844 |
| DXCM@2005-04-14 | DXCM | 0.040% | 5.2% | 2432 |
| GME@2004-01-02 | GME | -0.039% | -5.2% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.038% | 5.1% | 442 |
| CROX@2006-02-08 | CROX | 0.037% | 4.9% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00155 | 151.2% | -0.2346% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00160 | 130.0% | 0.2087% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00201 | -92.8% | 0.1863% | 2.5% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00153 | 112.2% | -0.1716% | -2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00177 | 95.2% | -0.1685% | -2.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00239 | 68.6% | -0.1639% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00130 | 114.4% | 0.1492% | 2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00160 | 91.1% | 0.1460% | 1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1385% | -1.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00132 | 103.9% | -0.1371% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -151% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.84% against 0.81%).
- Against the market: long side 0.62% a year (Sharpe 0.39), short side 0.18% (Sharpe 0.15; positive = its names lagged the market); long share 78%. Raw: long 8.50%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.04 | 0.31 |
| mid | 105% | 0.85% | 0.89 | 0.33 |
| high | -0% | -0.00% | -0.00 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.053% | 6.5% | 2331 |
| GME@2004-01-02 | GME | -0.046% | -5.6% | 2285 |
| WTW@2004-01-02 | WW | 0.045% | 5.5% | 2411 |
| HZNP@2011-07-28 | HZNP | 0.040% | 5.0% | 2008 |
| STRP@2013-08-01 |  | -0.040% | -4.9% | 565 |
| DXCM@2005-04-14 | DXCM | 0.039% | 4.7% | 2432 |
| AMC@2013-12-18 | AMC | -0.038% | -4.7% | 1127 |
| ANGI@2011-11-17 | ANGI | -0.037% | -4.5% | 1724 |
| NVCR@2015-10-02 | NVCR | 0.036% | 4.4% | 1113 |
| ENPH@2012-03-30 | ENPH | 0.036% | 4.4% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00154 | 130.0% | 0.2000% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1971% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1804% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00190 | -92.8% | 0.1764% | 2.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00145 | 114.4% | 0.1662% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00152 | 97.6% | -0.1484% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00128 | 112.2% | -0.1433% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00150 | 95.2% | -0.1425% | -1.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00154 | 91.1% | 0.1401% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1244% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.76 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **59,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
