# r2_an79_sr_confirmed_move__nbdiv

As main with the confirmed weight 2.5 s min(conf / NB[d-1], 1) (the share of the stock's brokers that confirm).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.46 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 19% / 1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.63 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.10 |
| residual Sharpe after momentum and reversal | 0.46 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.68 |
| rank IC x 100 | 0.17 | 0.21 |
| IC t-stat | 3.17 | 3.18 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.34 |
| Sharpe, gross, best-net half-life | 0.67 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.34 |
| best-net half-life | 40 | 60 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.67 | **0.46** | 0.10 | 0.10 | 0.08 |
| unsmoothed (h0) | 0.24 | -0.11 | 0.15 | 0.28 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.08 | 0.09 | -0.05 | -0.01 | 0.09 | 0.22 | -0.17 | 0.16 | -0.03 | -0.10 | -0.05 | 0.02 | -0.02 | 0.16 | 0.12 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.24 | -2.64% | 3.14% | 24.9% |
| 2 | -0.56 | 0.21 | -1.62% | 1.98% | 15.7% |
| 5 | -0.30 | 0.36 | -0.78% | 1.44% | 11.4% |
| 10 | -0.04 | 0.54 | -0.10% | 1.05% | 8.3% |
| 20 | 0.18 | 0.67 | 0.35% | 0.74% | 5.9% |
| 40 | 0.24 | 0.67 | 0.45% | 0.54% | 4.3% |
| 60 | 0.22 | 0.62 | 0.41% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.17 | 0.14 | 0.12 | 0.10 | 0.12 | 0.11 | 0.12 | 0.13 | 0.14 | 0.14 | 0.14 | 0.17 | 0.15 | 0.12 | 0.12 | 0.08 | 0.08 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.47 | 0.92 | -0.03 | -1.24 | 1.30 | 0.86 |
| 2013 | 0.08 | 2.21 | 1.47 | 0.01 | -1.52 | 2.32 | 1.68 |
| 2014 | 0.11 | 0.35 | -0.14 | -0.31 | -1.62 | 0.28 | -0.14 |
| 2015 | -0.17 | 0.30 | -0.20 | -0.71 | -1.92 | 0.27 | -0.15 |
| 2016 | 0.41 | 0.03 | -0.46 | 1.34 | 0.28 | -0.24 | -0.67 |
| 2017 | 0.07 | 0.66 | 0.12 | 0.70 | -0.65 | 0.71 | 0.25 |
| 2018 | 0.17 | 2.38 | 1.81 | -0.30 | -1.64 | 2.08 | 1.60 |
| 2019 | 0.26 | -1.08 | -1.59 | -0.19 | -1.42 | -1.15 | -1.58 |
| 2020 | 0.02 | 0.58 | 0.20 | -0.66 | -1.33 | 0.86 | 0.49 |
| 2021 | 0.67 | 0.72 | 0.30 | 2.66 | 1.65 | 0.92 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.67

- Top 1% of name-days: 10% of the gross P&L (19% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.39% against 1.34%).
- Against the market: long side 1.09% a year (Sharpe 0.61), short side 0.25% (Sharpe 0.17; positive = its names lagged the market); long share 81%. Raw: long 8.95%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.10% | 0.10 | 0.16 |
| mid | 33% | 0.44% | 0.38 | 0.35 |
| high | 60% | 0.80% | 0.66 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.085% | 6.3% | 438 |
| CWEI@2004-01-02 |  | -0.084% | -6.2% | 1194 |
| TSLA@2010-06-29 | TSLA | 0.066% | 4.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.059% | 4.4% | 2006 |
| AVII@2004-01-02 | SRPT | -0.056% | -4.1% | 2323 |
| BE@2018-07-25 | BE | -0.052% | -3.8% | 461 |
| SAM@2004-01-02 | SAM | -0.051% | -3.8% | 2384 |
| EDMC@2009-10-02 | EDMC | -0.050% | -3.7% | 147 |
| SAGE@2014-07-18 | SAGE | 0.050% | 3.7% | 1039 |
| MNTA@2004-06-22 |  | 0.049% | 3.6% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00477 | -92.8% | 0.4424% | 3.3% | yes |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00547 | 70.0% | 0.3828% | 2.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00488 | 74.1% | -0.3620% | -2.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00467 | 69.2% | 0.3227% | 2.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00500 | -55.0% | 0.2750% | 2.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00479 | 51.2% | -0.2457% | -1.8% |  |
| 2012-05-21 | PVA@2004-01-02 | PVA | 0.01396 | 17.2% | 0.2404% | 1.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00454 | -51.9% | 0.2354% | 1.8% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00615 | -38.1% | -0.2340% | -1.7% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00522 | -44.4% | 0.2319% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -174% of the gross P&L (14% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.94% against 0.74%).
- Against the market: long side 0.89% a year (Sharpe 0.32), short side -0.12% (Sharpe -0.05; positive = its names lagged the market); long share 115%. Raw: long 8.74%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.03% | -0.02 | 0.16 |
| mid | 10% | 0.07% | 0.04 | 0.35 |
| high | 94% | 0.70% | 0.35 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.155% | -20.8% | 713 |
| CWEI@2004-01-02 | CWEI | -0.103% | -13.9% | 235 |
| FD@2004-01-02 | M | -0.103% | -13.9% | 662 |
| SOLR@2008-07-24 |  | 0.098% | 13.2% | 160 |
| SPWRA@2008-09-30 | SPWR | 0.096% | 13.0% | 982 |
| FTCH@2018-09-21 | FTCH | 0.092% | 12.4% | 126 |
| VVUS@2004-01-02 | VVUS | -0.089% | -12.0% | 261 |
| PTLA@2013-05-22 | PTLA | -0.087% | -11.7% | 125 |
| RETA@2016-05-26 | RETA | 0.081% | 10.9% | 154 |
| PCRX@2011-02-03 | PCRX | -0.079% | -10.6% | 812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01051 | -62.2% | -0.6535% | -8.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00246 | 230.9% | -0.5678% | -7.6% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01580 | 35.7% | -0.5641% | -7.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00602 | -86.4% | -0.5198% | -7.0% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01099 | 45.6% | -0.5014% | -6.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00539 | -92.8% | 0.4997% | 6.7% | yes |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01297 | -38.1% | -0.4936% | -6.6% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01086 | 44.9% | -0.4875% | -6.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00664 | 71.9% | 0.4773% | 6.4% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.02677 | 17.8% | -0.4763% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.22 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **94,383**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
