# r2_fc8_profit_trend

Slope of gross_profit_q / assets[1] over the last 8 quarters (all required) on a time index with quarter-of-year intercepts; dated by the latest input, state (FC8 a).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 13% / 62% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.23 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.44 | 0.19 |
| residual Sharpe after momentum and reversal | 0.46 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.23 |
| rank IC x 100 | 0.34 | 0.37 |
| IC t-stat | 3.57 | 3.60 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.59 |
| Sharpe, gross, best-net half-life | 0.53 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | -0.04 |
| best-net half-life | 60 | 10 |
| style R² | 0.10 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.46** | 0.09 | -0.00 | 0.05 |
| unsmoothed (h0) | 0.44 | 0.35 | 0.14 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.01 | -0.00 | 0.02 | -0.02 | 0.24 | 0.00 | 0.12 | 0.01 | -0.00 | -0.06 | -0.01 | -0.04 | 0.19 | 0.10 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.44 | 0.12% | 0.39% | 3.1% |
| 2 | 0.11 | 0.44 | 0.18% | 0.34% | 2.7% |
| 5 | 0.14 | 0.47 | 0.24% | 0.32% | 2.5% |
| 10 | 0.16 | 0.48 | 0.28% | 0.31% | 2.4% |
| 20 | 0.18 | 0.50 | 0.31% | 0.30% | 2.4% |
| 40 | 0.18 | 0.50 | 0.32% | 0.29% | 2.3% |
| 60 | 0.22 | 0.53 | 0.37% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.32 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.30 | 0.31 | 0.29 | 0.30 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.00 | 0.85 | 0.53 | 1.43 | 1.06 | 0.85 | 0.53 |
| 2013 | 0.23 | 0.36 | -0.03 | 0.43 | -0.03 | 0.36 | -0.03 |
| 2014 | 0.86 | 3.21 | 2.83 | 2.92 | 2.46 | 3.21 | 2.83 |
| 2015 | 0.68 | 1.10 | 0.75 | 0.56 | 0.13 | 1.10 | 0.75 |
| 2016 | 0.17 | -0.55 | -0.85 | -0.78 | -1.12 | -0.55 | -0.85 |
| 2017 | 0.76 | 0.33 | 0.05 | 0.81 | 0.49 | 0.33 | 0.05 |
| 2018 | 0.03 | 0.38 | 0.08 | -0.03 | -0.40 | 0.38 | 0.08 |
| 2019 | -0.27 | 0.16 | -0.21 | -0.65 | -1.09 | 0.16 | -0.21 |
| 2020 | -0.69 | -1.28 | -1.58 | -2.09 | -2.43 | -1.28 | -1.58 |
| 2021 | 0.67 | 1.64 | 1.38 | 2.35 | 2.03 | 1.64 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 15% of the gross P&L (13% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.88% against 0.91%).
- Against the market: long side 1.38% a year (Sharpe 0.76), short side -0.47% (Sharpe -0.27; positive = its names lagged the market); long share 152%. Raw: long 9.25%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.16% | 0.17 | 0.31 |
| mid | 57% | 0.51% | 0.52 | 0.32 |
| high | 25% | 0.23% | 0.26 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.072% | 7.9% | 442 |
| RUBI@2014-04-02 | MGNI | 0.071% | 7.8% | 795 |
| GPAC@2015-10-29 | PRPL | 0.060% | 6.7% | 442 |
| EXAS@2004-01-02 | EXAS | 0.058% | 6.3% | 1974 |
| SPWRA@2008-09-30 | SPWR | 0.056% | 6.2% | 2205 |
| NVCR@2015-10-02 | NVCR | 0.051% | 5.6% | 1051 |
| DDS@2004-01-02 | DDS | 0.050% | 5.5% | 2460 |
| LE@2014-04-07 | LE | 0.049% | 5.4% | 1653 |
| HZNP@2011-07-28 | HZNP | 0.048% | 5.3% | 1993 |
| YELP@2012-03-02 | YELP | 0.048% | 5.2% | 1973 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00183 | 151.2% | -0.2769% | -3.1% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00526 | 51.7% | 0.2717% | 3.0% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00813 | -32.8% | 0.2663% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00184 | 130.0% | 0.2395% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00122 | 170.8% | 0.2089% | 2.3% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00706 | -27.6% | -0.1944% | -2.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00198 | 91.1% | 0.1807% | 2.0% |  |
| 2012-02-23 | GTI@2004-01-02 | GTI | -0.01271 | -14.1% | 0.1789% | 2.0% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | 0.00551 | -29.8% | -0.1644% | -1.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00263 | 61.9% | -0.1631% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.75% against 0.76%).
- Against the market: long side 1.26% a year (Sharpe 0.69), short side -0.51% (Sharpe -0.30; positive = its names lagged the market); long share 168%. Raw: long 9.14%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.11% | 0.12 | 0.31 |
| mid | 44% | 0.34% | 0.35 | 0.32 |
| high | 41% | 0.31% | 0.35 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.064% | 8.4% | 442 |
| LE@2014-04-07 | LE | 0.064% | 8.3% | 1653 |
| RUBI@2014-04-02 | MGNI | 0.057% | 7.4% | 795 |
| NVCR@2015-10-02 | NVCR | 0.056% | 7.4% | 1051 |
| EXAS@2004-01-02 | EXAS | 0.056% | 7.3% | 1972 |
| GPAC@2015-10-29 | PRPL | 0.052% | 6.8% | 442 |
| YELP@2012-03-02 | YELP | 0.051% | 6.7% | 1973 |
| HZNP@2011-07-28 | HZNP | 0.047% | 6.2% | 1993 |
| ETSY@2015-04-16 | ETSY | 0.047% | 6.2% | 1219 |
| GPS@2004-01-02 | GPS | -0.046% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00539 | 51.7% | 0.2788% | 3.7% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00741 | -32.8% | 0.2426% | 3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00156 | 151.2% | -0.2365% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00165 | 130.0% | 0.2151% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1987% | 2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00197 | -92.8% | 0.1828% | 2.4% | yes |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00641 | -27.6% | -0.1765% | -2.3% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00900 | 18.8% | -0.1690% | -2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00182 | 91.1% | 0.1657% | 2.2% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00772 | -19.7% | 0.1523% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.51 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **38,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
