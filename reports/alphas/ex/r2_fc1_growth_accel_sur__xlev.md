# r2_fc1_growth_accel_sur__xlev

The main score minus its cross-sectional fit on the level of revenue growth G4: acceleration beyond the growth level investors anchor on.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 14% / 8% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.17 |
| residual Sharpe after momentum and reversal | 0.39 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.34 |
| rank IC x 100 | 0.16 | 0.21 |
| IC t-stat | 2.26 | 2.52 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.50 |
| Sharpe, gross, best-net half-life | 0.44 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.39** | 0.08 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.29 | 0.33 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.01 | -0.10 | -0.03 | 0.05 | -0.18 | 0.22 | -0.01 | -0.23 | 0.17 | 0.07 | 0.06 | 0.08 | 0.13 | -0.38 | 0.36 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.29 | -0.86% | 0.97% | 7.7% |
| 2 | -0.63 | 0.10 | -0.80% | 0.68% | 5.4% |
| 5 | -0.54 | 0.07 | -0.72% | 0.56% | 4.5% |
| 10 | -0.41 | 0.12 | -0.56% | 0.47% | 3.8% |
| 20 | -0.20 | 0.28 | -0.29% | 0.43% | 3.4% |
| 40 | -0.03 | 0.39 | -0.04% | 0.39% | 3.1% |
| 60 | 0.05 | 0.44 | 0.09% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.13 | 0.13 | 0.12 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.12 | 0.09 | 0.11 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 2.47 | 2.04 | 0.16 | -0.92 | 2.47 | 2.04 |
| 2013 | 0.37 | 0.79 | 0.26 | 1.31 | -0.05 | 0.79 | 0.26 |
| 2014 | 0.09 | 0.16 | -0.33 | -0.70 | -1.99 | 0.16 | -0.33 |
| 2015 | 0.09 | 0.23 | -0.27 | 0.42 | -0.76 | 0.23 | -0.27 |
| 2016 | 0.41 | 0.45 | 0.02 | 1.10 | 0.01 | 0.45 | 0.02 |
| 2017 | -0.26 | 0.57 | 0.18 | -0.37 | -1.45 | 0.57 | 0.18 |
| 2018 | 0.41 | -0.41 | -0.81 | 1.48 | 0.47 | -0.41 | -0.81 |
| 2019 | 0.12 | -0.32 | -0.72 | -0.28 | -1.34 | -0.32 | -0.72 |
| 2020 | 0.00 | -1.31 | -1.63 | -0.74 | -1.48 | -1.31 | -1.63 |
| 2021 | 0.43 | 2.21 | 1.92 | 0.89 | 0.17 | 2.21 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.67% against 0.71%).
- Against the market: long side 0.87% a year (Sharpe 0.76), short side -0.17% (Sharpe -0.14; positive = its names lagged the market); long share 125%. Raw: long 8.74%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.27% | 0.29 | 0.32 |
| mid | 11% | 0.08% | 0.08 | 0.34 |
| high | 50% | 0.36% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.075% | 10.6% | 565 |
| EDMC@2009-10-02 | EDMC | 0.057% | 8.0% | 125 |
| SGMS@2004-01-02 | SGMS | -0.045% | -6.3% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.044% | 6.2% | 2307 |
| BLNK@2018-02-14 | BLNK | -0.043% | -6.1% | 336 |
| ADMS@2014-04-10 | ADMS | 0.042% | 5.9% | 819 |
| ITMN@2004-01-02 |  | -0.037% | -5.2% | 551 |
| W@2014-10-02 | W | -0.036% | -5.1% | 1474 |
| EXAS@2004-01-02 | EXAS | -0.035% | -5.0% | 2114 |
| COHR@2004-01-02 | COHR | 0.035% | 4.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00249 | 151.2% | 0.3765% | 5.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00145 | 170.8% | -0.2475% | -3.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00254 | -92.8% | -0.2354% | -3.3% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00261 | 86.9% | 0.2268% | 3.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00160 | 130.0% | -0.2075% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00156 | 130.4% | -0.2031% | -2.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00222 | 89.7% | 0.1995% | 2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00176 | 112.2% | 0.1978% | 2.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00234 | -82.8% | 0.1935% | 2.7% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00141 | 120.1% | -0.1696% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -41% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.40% against 0.36%).
- Against the market: long side 0.72% a year (Sharpe 0.79), short side -0.35% (Sharpe -0.35; positive = its names lagged the market); long share 193%. Raw: long 8.58%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.40% | 0.54 | 0.31 |
| mid | -6% | -0.02% | -0.03 | 0.33 |
| high | -5% | -0.02% | -0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.048% | 13.2% | 508 |
| W@2014-10-02 | W | -0.037% | -10.2% | 1353 |
| YELL@2004-01-02 | YRCW | -0.037% | -10.1% | 1300 |
| EDMC@2009-10-02 | EDMC | 0.034% | 9.3% | 120 |
| BLNK@2018-02-14 | BLNK | -0.033% | -9.0% | 295 |
| CWEI@2004-01-02 |  | 0.031% | 8.7% | 988 |
| ADMS@2014-04-10 | ADMS | 0.031% | 8.7% | 748 |
| SIG@2004-11-16 | SIG | 0.030% | 8.4% | 2267 |
| OSUR@2004-01-02 | OSUR | 0.030% | 8.4% | 1217 |
| UNT@2004-01-02 | UNT | 0.030% | 8.2% | 1760 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00188 | 130.4% | -0.2447% | -6.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00153 | 151.2% | 0.2311% | 6.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00122 | 170.8% | -0.2083% | -5.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00144 | 112.2% | 0.1615% | 4.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00155 | -92.8% | -0.1438% | -4.0% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00123 | 114.4% | 0.1406% | 3.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1370% | -3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1369% | -3.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00138 | 86.9% | 0.1200% | 3.3% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00206 | 55.5% | 0.1143% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.16 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **11,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
