# r2_in50_vest_retention__yoy_w60

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 60, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.39 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 163% / 13% / -43% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.35 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.35 |
| residual Sharpe after momentum and reversal | 0.67 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.32 |
| rank IC x 100 | -0.11 | -0.14 |
| IC t-stat | -1.42 | -1.62 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.18 |
| Sharpe, gross, best-net half-life | 0.43 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.24 |
| best-net half-life | 10 | 10 |
| style R² | 0.19 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.43 | **0.67** | -0.14 | -0.01 | 0.17 |
| unsmoothed (h0) | 0.40 | 0.67 | -0.15 | -0.04 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | 0.01 | -0.08 | 0.04 | 0.01 | -0.00 | -0.39 | 0.06 | -0.05 | -0.10 | 0.13 | 0.10 | 0.10 | 0.03 | -0.13 | 0.19 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.40 | -0.73% | 1.17% | 9.3% |
| 2 | -0.37 | 0.31 | -0.62% | 0.90% | 7.1% |
| 5 | -0.33 | 0.30 | -0.55% | 0.79% | 6.3% |
| 10 | -0.17 | 0.43 | -0.27% | 0.71% | 5.6% |
| 20 | -0.18 | 0.41 | -0.26% | 0.61% | 4.8% |
| 40 | -0.35 | 0.21 | -0.47% | 0.49% | 3.9% |
| 60 | -0.24 | 0.29 | -0.31% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.13 | -0.14 | -0.14 | -0.14 | -0.14 | -0.18 | -0.20 | -0.19 | -0.17 | -0.19 | -0.16 | -0.15 | -0.17 | -0.19 | -0.15 | -0.14 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.46 | -1.41 | -2.07 | -1.66 | -2.68 | -1.41 | -2.07 |
| 2013 | 0.16 | 1.17 | 0.43 | 2.08 | 1.02 | 1.17 | 0.43 |
| 2014 | 0.17 | 2.18 | 1.47 | 2.82 | 1.74 | 2.18 | 1.47 |
| 2015 | -0.04 | 1.72 | 0.97 | 1.22 | 0.28 | 1.72 | 0.97 |
| 2016 | 0.24 | 1.87 | 1.28 | 2.06 | 1.21 | 1.87 | 1.28 |
| 2017 | -0.50 | -0.27 | -0.88 | -0.92 | -1.83 | -0.27 | -0.88 |
| 2018 | -0.26 | 0.09 | -0.49 | -0.21 | -0.99 | 0.09 | -0.49 |
| 2019 | -0.23 | 0.57 | -0.05 | 0.51 | -0.34 | 0.57 | -0.05 |
| 2020 | 0.03 | 0.81 | 0.35 | 0.46 | -0.09 | 0.81 | 0.35 |
| 2021 | -0.25 | -1.86 | -2.40 | -1.65 | -2.41 | -1.86 | -2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.43

- Top 1% of name-days: 163% of the gross P&L (13% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.61% against 0.68%).
- Against the market: long side 0.62% a year (Sharpe 0.43), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 89%. Raw: long 8.47%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.11% | 0.13 | 0.23 |
| mid | 58% | 0.40% | 0.40 | 0.32 |
| high | 25% | 0.17% | 0.16 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.098% | -14.3% | 312 |
| REGN@2004-01-02 | REGN | 0.076% | 11.1% | 2251 |
| TSLA@2010-06-29 | TSLA | -0.076% | -11.0% | 1110 |
| PLUG@2004-01-02 | PLUG | -0.075% | -10.9% | 157 |
| JDSU@2004-01-02 | VIAV | -0.066% | -9.7% | 2505 |
| AAPL@2004-01-02 | AAPL | -0.065% | -9.6% | 2358 |
| SABR@2014-04-17 | SABR | 0.059% | 8.6% | 1227 |
| UNT@2004-01-02 | UNT | 0.054% | 7.9% | 761 |
| ENPH@2012-03-30 | ENPH | -0.054% | -7.9% | 640 |
| WBMD@2005-09-29 |  | -0.051% | -7.5% | 1406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00394 | -92.8% | 0.3657% | 5.3% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00323 | 87.7% | 0.2836% | 4.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00381 | -72.0% | -0.2742% | -4.0% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00377 | -66.0% | 0.2485% | 3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00158 | 151.2% | 0.2382% | 3.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00358 | 65.0% | -0.2325% | -3.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00394 | -55.0% | 0.2167% | 3.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00387 | -51.9% | 0.2004% | 2.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00389 | 51.2% | -0.1995% | -2.9% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00689 | -28.5% | -0.1965% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 165% of the gross P&L (12% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.61% against 0.68%).
- Against the market: long side 0.81% a year (Sharpe 0.50), short side -0.11% (Sharpe -0.06; positive = its names lagged the market); long share 116%. Raw: long 8.67%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.09% | 0.10 | 0.22 |
| mid | 93% | 0.64% | 0.57 | 0.31 |
| high | -6% | -0.04% | -0.03 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.101% | -14.7% | 310 |
| TSLA@2010-06-29 | TSLA | -0.098% | -14.4% | 1059 |
| PLUG@2004-01-02 | PLUG | -0.092% | -13.4% | 129 |
| CVLT@2006-09-22 | CVLT | -0.076% | -11.1% | 2481 |
| REGN@2004-01-02 | REGN | 0.069% | 10.1% | 2044 |
| ENPH@2012-03-30 | ENPH | -0.065% | -9.5% | 577 |
| SABR@2014-04-17 | SABR | 0.064% | 9.3% | 1139 |
| COLL@2015-05-07 | COLL | 0.058% | 8.5% | 719 |
| DERM@2014-10-03 | DERM | -0.058% | -8.5% | 186 |
| WBMD@2005-09-29 |  | -0.055% | -8.0% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00379 | -92.8% | 0.3511% | 5.1% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00378 | 87.7% | 0.3315% | 4.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00479 | -66.0% | 0.3164% | 4.6% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00412 | -72.0% | -0.2965% | -4.3% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00430 | 65.0% | -0.2795% | -4.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00447 | -51.9% | 0.2316% | 3.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00416 | -55.0% | 0.2285% | 3.3% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00417 | -50.7% | 0.2115% | 3.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00407 | 51.2% | -0.2088% | -3.1% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | 0.00576 | 36.0% | 0.2070% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.01 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **82,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
