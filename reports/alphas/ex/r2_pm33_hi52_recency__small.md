# r2_pm33_hi52_recency__small

Recency, less liquid half of the universe only (catalogue: stronger there).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.36 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.48 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 14% / 15% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.37 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.30 |
| residual Sharpe after momentum and reversal | 0.36 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.43 |
| rank IC x 100 | 0.40 | 0.57 |
| IC t-stat | 3.84 | 4.33 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.94 |
| Sharpe, gross, best-net half-life | 0.46 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.23 |
| best-net half-life | 10 | 60 |
| style R² | 0.72 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.46 | **0.36** | 0.58 | -0.04 | 0.76 |
| unsmoothed (h0) | 0.41 | 0.24 | 0.55 | -0.03 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.17 | 0.02 | -0.01 | -0.00 | -0.12 | 0.80 | 0.04 | 0.24 | 0.26 | -0.26 | -0.30 | -0.17 | -0.21 | 0.17 | 0.72 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.41 | -0.09% | 1.07% | 8.5% |
| 2 | 0.11 | 0.42 | 0.34% | 0.67% | 5.3% |
| 5 | 0.18 | 0.45 | 0.55% | 0.54% | 4.3% |
| 10 | 0.23 | 0.46 | 0.68% | 0.46% | 3.7% |
| 20 | 0.22 | 0.43 | 0.67% | 0.40% | 3.2% |
| 40 | 0.20 | 0.39 | 0.61% | 0.36% | 2.9% |
| 60 | 0.21 | 0.40 | 0.66% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.40 | 0.40 | 0.40 | 0.41 | 0.42 | 0.42 | 0.42 | 0.41 | 0.41 | 0.42 | 0.41 | 0.42 | 0.43 | 0.41 | 0.43 | 0.42 | 0.41 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.47 | 0.14 | 0.10 | -0.47 | 0.47 | 0.14 |
| 2013 | 0.44 | 0.64 | 0.29 | 1.36 | 0.44 | 0.64 | 0.29 |
| 2014 | 0.12 | 0.24 | -0.10 | 0.21 | -0.40 | 0.24 | -0.10 |
| 2015 | 1.13 | 2.00 | 1.80 | 1.90 | 1.54 | 2.00 | 1.80 |
| 2016 | -0.02 | -1.55 | -1.82 | -1.50 | -2.03 | -1.55 | -1.82 |
| 2017 | 0.38 | 0.86 | 0.59 | 0.72 | 0.22 | 0.86 | 0.59 |
| 2018 | 0.55 | 1.04 | 0.77 | 1.05 | 0.59 | 1.04 | 0.77 |
| 2019 | 0.15 | -0.03 | -0.26 | -0.15 | -0.57 | -0.03 | -0.26 |
| 2020 | 0.19 | -0.08 | -0.24 | -0.18 | -0.41 | -0.08 | -0.24 |
| 2021 | 0.81 | 1.27 | 1.04 | 1.12 | 0.64 | 1.27 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.46

- Top 1% of name-days: -39% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.42% against 1.39%).
- Against the market: long side 1.16% a year (Sharpe 0.54), short side 0.25% (Sharpe 0.11; positive = its names lagged the market); long share 82%. Raw: long 9.02%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.85% | 0.41 | 0.66 |
| mid | 37% | 0.51% | 0.35 | 0.34 |
| high | 2% | 0.03% | 0.49 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.066% | 4.8% | 694 |
| TROX@2012-06-18 | TROX | 0.061% | 4.4% | 1654 |
| MGNX@2013-10-10 | MGNX | -0.051% | -3.7% | 1741 |
| PRTA@2012-12-21 | PRTA | 0.050% | 3.6% | 1910 |
| COUP@2014-03-07 | QUOT | -0.048% | -3.4% | 1722 |
| AEGR@2010-10-22 | AEGR | 0.047% | 3.4% | 816 |
| ATRO@2004-01-02 | ATRO | -0.045% | -3.3% | 1889 |
| VSTO@2015-02-10 | VSTO | 0.045% | 3.2% | 1490 |
| ZGNX@2010-11-23 | ZGNX | 0.044% | 3.2% | 1573 |
| STRP@2013-08-01 |  | 0.043% | 3.1% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00209 | 172.2% | 0.3602% | 2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00172 | 193.5% | -0.3334% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 230.9% | -0.2702% | -1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00171 | 130.0% | -0.2225% | -1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00167 | 124.5% | 0.2077% | 1.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00224 | 85.2% | -0.1906% | -1.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00198 | 83.4% | 0.1655% | 1.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00218 | 74.1% | 0.1617% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00194 | -81.2% | -0.1575% | -1.1% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00198 | 78.7% | 0.1556% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -42% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.32% against 1.23%).
- Against the market: long side 1.03% a year (Sharpe 0.48), short side 0.20% (Sharpe 0.09; positive = its names lagged the market); long share 83%. Raw: long 8.91%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.88% | 0.42 | 0.67 |
| mid | 29% | 0.35% | 0.25 | 0.33 |
| high | -0% | -0.00% | -0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.060% | 4.9% | 1487 |
| PRTA@2012-12-21 | PRTA | 0.048% | 3.9% | 1900 |
| AXSM@2015-11-19 | AXSM | 0.047% | 3.8% | 467 |
| ATRO@2004-01-02 | ATRO | -0.047% | -3.8% | 1889 |
| ITCI@2014-01-31 | ITCI | -0.044% | -3.6% | 1395 |
| KRA@2009-12-17 | KRA | -0.043% | -3.5% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.040% | 3.3% | 378 |
| ASTM@2004-01-02 | VCEL | 0.040% | 3.3% | 822 |
| AEGR@2010-10-22 | AEGR | 0.039% | 3.2% | 385 |
| SCST@2004-01-02 | SAIA | 0.039% | 3.1% | 2393 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00222 | 172.2% | 0.3822% | 3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00182 | 193.5% | -0.3522% | -2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00201 | 130.0% | -0.2618% | -2.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00275 | -82.8% | -0.2278% | -1.9% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2271% | -1.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00281 | 74.1% | 0.2084% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00165 | 124.5% | 0.2049% | 1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00215 | 87.3% | 0.1874% | 1.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00210 | 85.2% | -0.1791% | -1.5% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00286 | 62.4% | 0.1784% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.44 | -2.19 |

## Trials

Trials in this window, every evaluation counted: **27,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
