# r2_ma26_aday_beta_spread__w504

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 504-session window (at least 40 A-days: about 63 in 504 sessions).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 13% / -14% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.43 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.26 | 0.15 |
| residual Sharpe after momentum and reversal | 0.58 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.46 |
| rank IC x 100 | 0.23 | 0.14 |
| IC t-stat | 0.94 | 0.46 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.49 |
| Sharpe, gross, best-net half-life | 0.55 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.18 |
| best-net half-life | 60 | 20 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.58** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.29 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.07 | -0.04 | 0.08 | -0.19 | 0.07 | 0.05 | 0.08 | 0.04 | -0.05 | -0.07 | -0.10 | -0.05 | -0.10 | 0.09 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.19 | 0.26 | -2.85% | 2.98% | 23.6% |
| 2 | -1.51 | 0.27 | -1.98% | 2.19% | 17.4% |
| 5 | -0.55 | 0.24 | -0.87% | 1.03% | 8.2% |
| 10 | 0.04 | 0.39 | 0.06% | 0.28% | 2.2% |
| 20 | 0.15 | 0.49 | 0.21% | 0.26% | 2.1% |
| 40 | 0.18 | 0.54 | 0.26% | 0.26% | 2.0% |
| 60 | 0.19 | 0.55 | 0.27% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.39 | 0.03 | -0.00 | 0.31 | 0.26 | -0.12 | 0.03 | 0.24 | -0.19 | -0.08 | 0.22 | 0.90 | 0.43 | -0.17 | -0.01 | 0.58 | 0.13 | -0.21 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 1.33 | 0.91 | 0.83 | -5.63 | 1.33 | 0.91 |
| 2013 | 0.40 | -0.85 | -1.41 | 0.22 | -6.04 | -0.85 | -1.41 |
| 2014 | -0.62 | 1.08 | 0.64 | -0.70 | -5.94 | 1.08 | 0.64 |
| 2015 | -0.89 | 1.13 | 0.73 | -0.82 | -5.15 | 1.13 | 0.73 |
| 2016 | -0.05 | -0.54 | -0.91 | -0.07 | -3.90 | -0.54 | -0.91 |
| 2017 | 0.55 | -0.67 | -1.08 | 0.02 | -4.75 | -0.67 | -1.08 |
| 2018 | 0.64 | 3.08 | 2.74 | 1.08 | -4.30 | 3.08 | 2.74 |
| 2019 | 0.18 | -0.39 | -0.82 | 0.02 | -5.63 | -0.39 | -0.82 |
| 2020 | 1.32 | 1.11 | 0.81 | 1.30 | -1.55 | 1.11 | 0.81 |
| 2021 | 0.04 | -0.29 | -0.57 | -0.00 | -3.66 | -0.29 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -70% of the gross P&L (13% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.78% against 0.77%).
- Against the market: long side 0.58% a year (Sharpe 0.70), short side 0.20% (Sharpe 0.22; positive = its names lagged the market); long share 74%. Raw: long 8.44%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.80% | 0.84 | 0.35 |
| mid | -12% | -0.09% | -0.10 | 0.33 |
| high | 7% | 0.06% | 0.08 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.064% | -8.3% | 440 |
| FLGT@2016-09-29 | FLGT | 0.060% | 7.7% | 441 |
| ALGN@2004-01-02 | ALGN | -0.051% | -6.6% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.047% | -6.1% | 334 |
| NVAX@2004-01-02 | NVAX | -0.042% | -5.4% | 974 |
| SNPS@2004-01-02 | SNPS | -0.037% | -4.8% | 2517 |
| POOL@2004-01-02 | POOL | 0.036% | 4.7% | 2517 |
| CVEw@2009-11-17 | CVE | -0.035% | -4.6% | 2304 |
| TMO@2004-01-02 | TMO | 0.035% | 4.6% | 2517 |
| MNK@2013-07-01 | MNK | 0.034% | 4.5% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00265 | 68.6% | 0.1818% | 2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00138 | 114.4% | -0.1574% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00121 | 112.2% | 0.1355% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00089 | 130.0% | 0.1162% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1162% | -1.5% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | 0.00249 | -46.3% | -0.1153% | -1.5% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00318 | 35.9% | -0.1141% | -1.5% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00276 | 41.0% | -0.1133% | -1.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00156 | -72.0% | -0.1123% | -1.5% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.00316 | 35.1% | -0.1109% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 15% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.15% against 0.16%).
- Against the market: long side 0.07% a year (Sharpe 0.18), short side 0.08% (Sharpe 0.23; positive = its names lagged the market); long share 46%. Raw: long 2.15%, short -2.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | 0.21% | 0.61 | 0.04 |
| mid | -1% | -0.00% | -0.01 | 0.04 |
| high | -34% | -0.05% | -0.22 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNCR@2006-06-15 | SNCR | -0.012% | -7.7% | 199 |
| AEM@2004-01-02 | AEM | 0.010% | 6.3% | 310 |
| MSG@2010-02-10 |  | -0.010% | -6.2% | 297 |
| FNV@2011-09-08 | FNV | 0.010% | 6.2% | 280 |
| GME@2004-01-02 | GME | -0.010% | -6.1% | 284 |
| RUBI@2014-04-02 | MGNI | 0.009% | 6.0% | 115 |
| SLCA@2012-02-01 | SLCA | 0.008% | 5.3% | 207 |
| ALGN@2004-01-02 | ALGN | -0.008% | -5.3% | 310 |
| MDR@2004-01-02 | MDR | 0.008% | 5.2% | 195 |
| ASPS@2009-08-10 | ASPS | 0.008% | 5.1% | 272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | CYT@2004-01-02 | CYT | -0.00251 | 27.1% | -0.0678% | -4.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00076 | 86.9% | 0.0659% | 4.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00076 | 72.5% | 0.0554% | 3.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00096 | 51.7% | 0.0496% | 3.2% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00062 | 79.9% | -0.0493% | -3.2% |  |
| 2016-05-06 | SNCR@2006-06-15 | SNCR | -0.00236 | 20.8% | -0.0491% | -3.1% |  |
| 2015-08-07 | LXU@2004-01-02 | LXU | -0.00138 | -34.4% | 0.0475% | 3.0% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00086 | 55.3% | 0.0475% | 3.0% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00125 | 35.9% | -0.0447% | -2.9% |  |
| 2019-08-02 | DLB@2005-02-17 | DLB | -0.00322 | -13.6% | 0.0438% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.15 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **63,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
