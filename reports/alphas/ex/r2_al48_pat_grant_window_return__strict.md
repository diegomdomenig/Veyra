# r2_al48_pat_grant_window_return__strict

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; grants matched by exact name only (catalogue D7), E_pat from them.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 12% / 27% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.27% / -0.97% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.26 |
| residual Sharpe after momentum and reversal | 0.30 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.37 |
| rank IC x 100 | 0.34 | 0.39 |
| IC t-stat | 2.78 | 2.93 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.83 |
| Sharpe, gross, best-net half-life | 0.44 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.30** | 0.37 | -0.02 | 0.34 |
| unsmoothed (h0) | 0.30 | 0.28 | 0.28 | -0.11 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | 0.09 | 0.04 | -0.03 | -0.04 | 0.54 | 0.04 | 0.18 | 0.15 | -0.22 | -0.19 | -0.18 | -0.14 | 0.15 | 0.32 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.30 | -0.23% | 0.79% | 6.3% |
| 2 | 0.04 | 0.35 | 0.09% | 0.58% | 4.6% |
| 5 | 0.11 | 0.38 | 0.30% | 0.49% | 3.9% |
| 10 | 0.15 | 0.40 | 0.41% | 0.43% | 3.4% |
| 20 | 0.17 | 0.40 | 0.47% | 0.39% | 3.1% |
| 40 | 0.21 | 0.43 | 0.60% | 0.36% | 2.8% |
| 60 | 0.23 | 0.44 | 0.67% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.34 | 0.36 | 0.35 | 0.35 | 0.33 | 0.33 | 0.31 | 0.33 | 0.33 | 0.33 | 0.34 | 0.32 | 0.33 | 0.35 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.03 | -0.19 | -0.70 | -1.16 | 0.03 | -0.19 |
| 2013 | 0.35 | 1.29 | 1.02 | 1.62 | 1.11 | 1.29 | 1.02 |
| 2014 | 0.37 | -0.17 | -0.43 | 1.38 | 0.89 | -0.17 | -0.43 |
| 2015 | 0.61 | -0.11 | -0.33 | 0.59 | 0.14 | -0.11 | -0.33 |
| 2016 | 0.19 | 1.03 | 0.78 | 0.52 | 0.08 | 1.03 | 0.78 |
| 2017 | 0.28 | -0.15 | -0.37 | -0.64 | -1.04 | -0.15 | -0.37 |
| 2018 | 1.07 | 1.09 | 0.89 | 1.19 | 0.81 | 1.09 | 0.89 |
| 2019 | 0.71 | 0.38 | 0.20 | 0.41 | 0.04 | 0.38 | 0.20 |
| 2020 | 0.14 | 0.63 | 0.47 | 0.16 | -0.11 | 0.63 | 0.47 |
| 2021 | -0.18 | 0.41 | 0.18 | -0.85 | -1.23 | 0.41 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -56% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.13% against 1.26%).
- Against the market: long side 2.27% a year (Sharpe 0.64), short side -0.97% (Sharpe -0.35; positive = its names lagged the market); long share 175%. Raw: long 10.10%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.05 | 0.31 |
| mid | 59% | 0.74% | 0.46 | 0.33 |
| high | 35% | 0.44% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.187% | 14.8% | 1279 |
| ENPH@2012-03-30 | ENPH | 0.134% | 10.7% | 989 |
| RNG@2013-09-27 | RNG | 0.114% | 9.1% | 1616 |
| GEVA@2011-11-04 |  | -0.100% | -7.9% | 547 |
| SPWRA@2008-09-30 | SPWR | 0.091% | 7.2% | 2331 |
| TSLA@2010-06-29 | TSLA | 0.091% | 7.2% | 2517 |
| OSK@2004-01-02 | OSK | -0.090% | -7.2% | 2517 |
| FLDM@2011-02-10 | FLDM | -0.088% | -7.0% | 881 |
| PLT@2004-01-02 | POLY | -0.088% | -6.9% | 2517 |
| AVAN@2008-04-07 | CLDX | 0.084% | 6.7% | 747 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00347 | 199.7% | 0.6925% | 5.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00493 | 119.6% | -0.5891% | -4.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00781 | 68.6% | 0.5357% | 4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00299 | 168.1% | -0.5033% | -4.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00635 | 76.3% | 0.4850% | 3.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00516 | 92.4% | 0.4764% | 3.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00608 | 72.7% | 0.4422% | 3.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00389 | 112.2% | -0.4364% | -3.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00533 | 78.6% | 0.4193% | 3.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00297 | 140.1% | 0.4167% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -58% of the gross P&L (11% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.62% against 0.81%).
- Against the market: long side 1.99% a year (Sharpe 0.59), short side -1.16% (Sharpe -0.43; positive = its names lagged the market); long share 239%. Raw: long 9.83%, short -9.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.06% | -0.04 | 0.31 |
| mid | 46% | 0.37% | 0.25 | 0.33 |
| high | 61% | 0.50% | 0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.120% | 14.8% | 1279 |
| ARRY@2004-01-02 |  | -0.105% | -12.9% | 1023 |
| ENPH@2012-03-30 | ENPH | 0.099% | 12.3% | 989 |
| SEDG@2015-03-26 | SEDG | 0.098% | 12.1% | 1449 |
| LPSN@2004-01-02 | LPSN | 0.096% | 11.9% | 1861 |
| CPS@2013-10-17 | CPS | 0.089% | 11.0% | 1428 |
| AFFY@2006-12-15 | AFFY | 0.087% | 10.8% | 290 |
| AAOI@2013-09-26 | AAOI | -0.083% | -10.3% | 1553 |
| ZONA@2004-01-02 | RPRX | 0.074% | 9.2% | 668 |
| GEB@2004-01-02 | INO | -0.074% | -9.2% | 1083 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00472 | 130.4% | 0.6159% | 7.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00298 | 199.7% | 0.5947% | 7.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00371 | 119.6% | -0.4433% | -5.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00639 | 68.6% | 0.4385% | 5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00187 | 230.9% | -0.4323% | -5.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00503 | -85.4% | 0.4291% | 5.3% | yes |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00474 | 76.3% | 0.3619% | 4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00309 | 112.2% | -0.3467% | -4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00392 | 87.7% | -0.3439% | -4.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00329 | 101.1% | 0.3325% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.17 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **46,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
