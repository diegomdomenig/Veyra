# r2_fc1_growth_accel_sur__xlev

The main score minus its cross-sectional fit on the level of revenue growth G4: acceleration beyond the growth level investors anchor on.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.18 |
| residual Sharpe after momentum and reversal | 0.40 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.35 |
| rank IC x 100 | 0.16 | 0.22 |
| IC t-stat | 2.33 | 2.55 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.53 |
| Sharpe, gross, best-net half-life | 0.45 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.40** | 0.08 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.30 | 0.35 | 0.02 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.01 | -0.10 | -0.03 | 0.04 | -0.18 | 0.22 | -0.01 | -0.22 | 0.17 | 0.07 | 0.06 | 0.07 | 0.12 | -0.37 | 0.35 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.30 | -0.84% | 0.97% | 7.7% |
| 2 | -0.64 | 0.09 | -0.81% | 0.68% | 5.4% |
| 5 | -0.56 | 0.05 | -0.74% | 0.56% | 4.5% |
| 10 | -0.41 | 0.12 | -0.56% | 0.47% | 3.8% |
| 20 | -0.20 | 0.28 | -0.29% | 0.43% | 3.4% |
| 40 | -0.03 | 0.39 | -0.04% | 0.39% | 3.1% |
| 60 | 0.06 | 0.45 | 0.09% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.13 | 0.13 | 0.12 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.12 | 0.09 | 0.11 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 2.27 | 1.83 | 0.27 | -0.81 | 2.27 | 1.83 |
| 2013 | 0.39 | 0.97 | 0.44 | 1.48 | 0.11 | 0.97 | 0.44 |
| 2014 | 0.10 | 0.43 | -0.07 | -0.62 | -1.93 | 0.43 | -0.07 |
| 2015 | 0.08 | 0.22 | -0.28 | 0.50 | -0.67 | 0.22 | -0.28 |
| 2016 | 0.40 | 0.44 | 0.02 | 1.08 | -0.01 | 0.44 | 0.02 |
| 2017 | -0.28 | 0.40 | 0.01 | -0.51 | -1.59 | 0.40 | 0.01 |
| 2018 | 0.39 | -0.35 | -0.75 | 1.39 | 0.39 | -0.35 | -0.75 |
| 2019 | 0.12 | -0.17 | -0.57 | -0.22 | -1.28 | -0.17 | -0.57 |
| 2020 | 0.01 | -1.24 | -1.55 | -0.75 | -1.50 | -1.24 | -1.55 |
| 2021 | 0.43 | 2.11 | 1.81 | 0.86 | 0.15 | 2.11 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 29% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.68% against 0.72%).
- Against the market: long side 0.95% a year (Sharpe 0.83), short side -0.24% (Sharpe -0.19; positive = its names lagged the market); long share 134%. Raw: long 8.82%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.28% | 0.29 | 0.32 |
| mid | 18% | 0.13% | 0.13 | 0.34 |
| high | 44% | 0.31% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.076% | 10.6% | 565 |
| EDMC@2009-10-02 | EDMC | 0.058% | 8.0% | 125 |
| SGMS@2004-01-02 | SGMS | -0.046% | -6.4% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.043% | -6.1% | 336 |
| NBIX@2004-01-02 | NBIX | 0.042% | 5.9% | 2307 |
| ADMS@2014-04-10 | ADMS | 0.042% | 5.8% | 819 |
| ITMN@2004-01-02 |  | -0.040% | -5.5% | 476 |
| EXAS@2004-01-02 | EXAS | -0.038% | -5.3% | 2114 |
| CCw@2015-06-19 | CC | 0.036% | 5.0% | 1296 |
| W@2014-10-02 | W | -0.035% | -4.9% | 1474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00249 | 151.2% | 0.3771% | 5.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00149 | 170.8% | -0.2550% | -3.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00256 | -92.8% | -0.2378% | -3.3% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00262 | 86.9% | 0.2277% | 3.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00158 | 130.0% | -0.2053% | -2.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00243 | -82.8% | 0.2010% | 2.8% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00153 | 130.4% | -0.1994% | -2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00176 | 112.2% | 0.1974% | 2.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00218 | 89.7% | 0.1952% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00140 | 120.1% | -0.1684% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -29% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.42% against 0.38%).
- Against the market: long side 0.77% a year (Sharpe 0.84), short side -0.38% (Sharpe -0.38; positive = its names lagged the market); long share 196%. Raw: long 8.63%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 0.42% | 0.56 | 0.30 |
| mid | 3% | 0.01% | 0.01 | 0.33 |
| high | -13% | -0.05% | -0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.048% | 12.7% | 508 |
| YELL@2004-01-02 | YRCW | -0.037% | -9.7% | 1300 |
| W@2014-10-02 | W | -0.037% | -9.7% | 1353 |
| EDMC@2009-10-02 | EDMC | 0.034% | 8.9% | 120 |
| BLNK@2018-02-14 | BLNK | -0.033% | -8.6% | 295 |
| CWEI@2004-01-02 |  | 0.031% | 8.3% | 988 |
| ADMS@2014-04-10 | ADMS | 0.031% | 8.3% | 748 |
| SIG@2004-11-16 | SIG | 0.031% | 8.3% | 2267 |
| UNT@2004-01-02 | UNT | 0.030% | 7.9% | 1760 |
| OSUR@2004-01-02 | OSUR | 0.030% | 7.9% | 1217 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00184 | 130.4% | -0.2398% | -6.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00153 | 151.2% | 0.2310% | 6.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00121 | 170.8% | -0.2073% | -5.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00146 | 112.2% | 0.1632% | 4.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00156 | -92.8% | -0.1448% | -3.8% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00124 | 114.4% | 0.1413% | 3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1383% | -3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1372% | -3.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00139 | 86.9% | 0.1205% | 3.2% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00205 | 55.5% | 0.1134% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **57,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
