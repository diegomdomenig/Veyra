# r2_in50_vest_retention__yoy_h126

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 30, H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.50 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.26 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 161% / 12% / -24% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.53 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 37% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.06 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.04 | -0.04 |
| residual Sharpe after momentum and reversal | 0.50 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.08 |
| rank IC x 100 | -0.10 | -0.12 |
| IC t-stat | -1.53 | -1.67 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.11 |
| Sharpe, gross, best-net half-life | 0.19 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.44 |
| best-net half-life | 60 | 20 |
| style R² | 0.16 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.24 | **0.50** | -0.11 | -0.03 | 0.18 |
| unsmoothed (h0) | 0.04 | 0.27 | -0.12 | -0.02 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | -0.09 | 0.03 | 0.05 | 0.02 | -0.39 | -0.00 | -0.15 | -0.03 | 0.17 | 0.13 | 0.11 | 0.08 | -0.15 | 0.16 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.04 | -0.92% | 0.73% | 5.8% |
| 2 | -0.63 | -0.01 | -0.84% | 0.57% | 4.5% |
| 5 | -0.51 | 0.07 | -0.67% | 0.51% | 4.1% |
| 10 | -0.46 | 0.09 | -0.60% | 0.47% | 3.8% |
| 20 | -0.31 | 0.24 | -0.39% | 0.43% | 3.4% |
| 40 | -0.34 | 0.18 | -0.41% | 0.37% | 3.0% |
| 60 | -0.30 | 0.19 | -0.36% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.11 | -0.13 | -0.15 | -0.13 | -0.12 | -0.14 | -0.13 | -0.13 | -0.13 | -0.14 | -0.14 | -0.13 | -0.12 | -0.11 | -0.12 | -0.12 | -0.12 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -1.71 | -2.30 | -1.58 | -2.41 | -0.85 | -1.39 |
| 2013 | 0.15 | 1.95 | 1.28 | 1.23 | 0.29 | 1.87 | 1.24 |
| 2014 | 0.08 | 0.46 | -0.16 | 1.30 | 0.42 | -0.44 | -1.02 |
| 2015 | -0.22 | 0.55 | -0.09 | 0.79 | -0.02 | 0.08 | -0.49 |
| 2016 | 0.03 | 1.64 | 1.13 | 0.98 | 0.25 | 0.37 | -0.12 |
| 2017 | -0.33 | -1.46 | -2.02 | -1.15 | -1.94 | -0.97 | -1.48 |
| 2018 | -0.04 | -0.13 | -0.66 | 0.19 | -0.57 | 0.25 | -0.20 |
| 2019 | 0.09 | 2.03 | 1.51 | 1.02 | 0.29 | 2.10 | 1.66 |
| 2020 | -0.21 | 0.47 | 0.01 | -0.35 | -0.90 | 0.63 | 0.21 |
| 2021 | -0.15 | -1.48 | -2.03 | -1.50 | -2.17 | -1.34 | -1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.24

- Top 1% of name-days: 161% of the gross P&L (12% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.31% against 0.29%).
- Against the market: long side 0.48% a year (Sharpe 0.40), short side -0.18% (Sharpe -0.16; positive = its names lagged the market); long share 162%. Raw: long 8.35%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.08% | 0.13 | 0.24 |
| mid | 150% | 0.44% | 0.55 | 0.32 |
| high | -79% | -0.23% | -0.29 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.058% | -19.9% | 334 |
| TRIP@2011-12-21 | TRIP | 0.051% | 17.4% | 2031 |
| UNT@2004-01-02 | UNT | 0.047% | 16.1% | 1359 |
| FOSL@2004-01-02 | FOSL | 0.046% | 15.8% | 2021 |
| INFN@2007-06-07 | INFN | -0.043% | -14.6% | 1887 |
| AAOI@2013-09-26 | AAOI | -0.040% | -13.7% | 1203 |
| ENPH@2012-03-30 | ENPH | -0.039% | -13.4% | 743 |
| PLT@2004-01-02 | POLY | 0.037% | 12.7% | 2446 |
| RNG@2013-09-27 | RNG | -0.036% | -12.2% | 1302 |
| AAPL@2004-01-02 | AAPL | -0.035% | -12.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00174 | 146.0% | -0.2542% | -8.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00218 | 87.7% | 0.1914% | 6.5% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00272 | -65.9% | -0.1791% | -6.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00247 | -72.0% | -0.1780% | -6.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00195 | 91.1% | -0.1779% | -6.1% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00344 | 42.6% | 0.1466% | 5.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00154 | -92.8% | 0.1426% | 4.9% | yes |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.00268 | 51.9% | 0.1392% | 4.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00088 | 151.2% | 0.1337% | 4.6% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00213 | -62.3% | -0.1325% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 812% of the gross P&L (12% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.05% against 0.06%).
- Against the market: long side 0.39% a year (Sharpe 0.30), short side -0.32% (Sharpe -0.25; positive = its names lagged the market); long share 605%. Raw: long 8.25%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -299% | -0.17% | -0.23 | 0.23 |
| mid | 685% | 0.38% | 0.46 | 0.32 |
| high | -286% | -0.16% | -0.18 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOSL@2004-01-02 | FOSL | 0.065% | 118.3% | 1820 |
| TRIP@2011-12-21 | TRIP | 0.064% | 115.0% | 1878 |
| TLRY@2018-07-19 | TLRY | -0.063% | -113.4% | 334 |
| SABR@2014-04-17 | SABR | 0.060% | 108.1% | 1384 |
| ENPH@2012-03-30 | ENPH | -0.047% | -85.7% | 703 |
| INFN@2007-06-07 | INFN | -0.042% | -75.0% | 1887 |
| REGN@2004-01-02 | REGN | 0.041% | 75.0% | 2509 |
| SPWRA@2008-09-30 | SPWR | -0.041% | -73.3% | 2147 |
| AAPL@2004-01-02 | AAPL | -0.040% | -72.3% | 2517 |
| VMW@2007-08-14 | VMW | 0.040% | 71.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00270 | 91.1% | -0.2462% | -44.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00165 | 146.0% | -0.2403% | -43.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00224 | 87.7% | 0.1961% | 35.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00263 | -72.0% | -0.1893% | -34.2% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00263 | -65.9% | -0.1735% | -31.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00182 | -92.8% | 0.1690% | 30.6% | yes |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00380 | 42.6% | 0.1618% | 29.3% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00235 | -66.0% | 0.1552% | 28.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00091 | 151.2% | 0.1375% | 24.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00334 | 39.7% | -0.1329% | -24.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.01 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **82,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
