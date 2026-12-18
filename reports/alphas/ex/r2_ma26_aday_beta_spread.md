# r2_ma26_aday_beta_spread

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 756-session window, at least 60 A-days, hold 1 (the catalogue's main).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 13% / -21% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.46 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.22 |
| residual Sharpe after momentum and reversal | 0.64 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.46 |
| rank IC x 100 | 0.28 | 0.17 |
| IC t-stat | 1.29 | 0.59 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.71 |
| Sharpe, gross, best-net half-life | 0.60 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.20 |
| best-net half-life | 60 | 10 |
| style R² | 0.14 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.64** | 0.05 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.38 | 0.41 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.06 | -0.07 | 0.10 | -0.23 | 0.12 | 0.09 | 0.13 | 0.05 | -0.12 | -0.15 | -0.15 | -0.12 | -0.05 | 0.14 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.25 | 0.38 | -2.79% | 2.98% | 23.6% |
| 2 | -1.32 | 0.53 | -1.67% | 2.19% | 17.4% |
| 5 | -0.38 | 0.43 | -0.59% | 1.02% | 8.1% |
| 10 | 0.24 | 0.58 | 0.36% | 0.27% | 2.1% |
| 20 | 0.25 | 0.59 | 0.37% | 0.25% | 2.0% |
| 40 | 0.25 | 0.59 | 0.37% | 0.25% | 2.0% |
| 60 | 0.26 | 0.60 | 0.38% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.67 | 0.09 | 0.18 | 0.24 | 0.52 | -0.02 | 0.27 | 0.08 | 0.10 | -0.00 | 0.38 | 0.87 | 0.42 | 0.25 | 0.23 | 0.50 | 0.27 | -0.24 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.34 | 0.97 | 0.29 | -5.63 | 1.34 | 0.97 |
| 2013 | 0.23 | -0.16 | -0.64 | -0.19 | -6.55 | -0.16 | -0.64 |
| 2014 | -0.25 | 1.45 | 1.01 | -0.47 | -5.52 | 1.45 | 1.01 |
| 2015 | -0.49 | 1.25 | 0.89 | -0.70 | -5.58 | 1.25 | 0.89 |
| 2016 | -0.42 | -1.24 | -1.64 | -0.32 | -3.95 | -1.24 | -1.64 |
| 2017 | 0.15 | -1.12 | -1.56 | -0.22 | -5.38 | -1.12 | -1.56 |
| 2018 | 1.59 | 3.27 | 2.95 | 2.69 | -4.08 | 3.27 | 2.95 |
| 2019 | 0.44 | -0.38 | -0.71 | 0.94 | -5.29 | -0.38 | -0.71 |
| 2020 | 1.32 | 1.29 | 0.99 | 1.44 | -1.40 | 1.29 | 0.99 |
| 2021 | -0.05 | -0.23 | -0.51 | -0.16 | -4.10 | -0.23 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -61% of the gross P&L (13% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.88% against 0.87%).
- Against the market: long side 0.69% a year (Sharpe 0.79), short side 0.19% (Sharpe 0.20; positive = its names lagged the market); long share 78%. Raw: long 8.55%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.85% | 0.79 | 0.35 |
| mid | -2% | -0.02% | -0.02 | 0.33 |
| high | 6% | 0.05% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.063% | -7.2% | 440 |
| NVAX@2004-01-02 | NVAX | -0.059% | -6.8% | 974 |
| FLGT@2016-09-29 | FLGT | 0.059% | 6.7% | 441 |
| POOL@2004-01-02 | POOL | 0.046% | 5.3% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.046% | -5.3% | 2517 |
| PTC@2004-01-02 | PAR | -0.042% | -4.8% | 441 |
| BLNK@2018-02-14 | BLNK | -0.039% | -4.4% | 334 |
| SNPS@2004-01-02 | SNPS | -0.038% | -4.4% | 2517 |
| TDG@2006-03-15 | TDG | 0.037% | 4.3% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.037% | -4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00258 | 68.6% | 0.1768% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1378% | 1.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00201 | 64.9% | -0.1306% | -1.5% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00361 | 35.9% | -0.1297% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1294% | -1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00145 | 87.3% | -0.1269% | -1.5% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00306 | 41.0% | -0.1253% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00110 | 112.2% | 0.1229% | 1.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00184 | 65.8% | 0.1208% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00092 | 130.0% | 0.1191% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.22% against 0.22%).
- Against the market: long side 0.05% a year (Sharpe 0.13), short side 0.16% (Sharpe 0.47; positive = its names lagged the market); long share 25%. Raw: long 2.14%, short -1.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.20% | 0.59 | 0.04 |
| mid | 29% | 0.06% | 0.20 | 0.04 |
| high | -19% | -0.04% | -0.16 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNCR@2006-06-15 | SNCR | -0.012% | -5.4% | 199 |
| EGY@2004-07-21 | EGY | 0.011% | 4.9% | 95 |
| EXAS@2004-01-02 | EXAS | -0.010% | -4.8% | 310 |
| RCII@2004-01-02 | RCII | -0.010% | -4.8% | 310 |
| MSG@2010-02-10 |  | -0.010% | -4.5% | 297 |
| GME@2004-01-02 | GME | -0.010% | -4.4% | 284 |
| LRN@2007-12-13 | LRN | 0.010% | 4.4% | 310 |
| ALGN@2004-01-02 | ALGN | -0.009% | -4.2% | 310 |
| AIR@2004-01-02 | AIR | 0.009% | 4.2% | 310 |
| LXU@2004-01-02 | LXU | 0.009% | 4.0% | 195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-08-07 | LXU@2004-01-02 | LXU | -0.00210 | -34.4% | 0.0723% | 3.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00114 | 51.7% | 0.0591% | 2.7% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00088 | 61.9% | -0.0545% | -2.5% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00146 | 35.9% | -0.0523% | -2.4% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | -0.00095 | 54.8% | -0.0519% | -2.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00076 | 62.5% | -0.0477% | -2.2% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00104 | 43.3% | -0.0452% | -2.1% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | -0.00095 | -45.4% | 0.0431% | 2.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00092 | 46.3% | 0.0428% | 2.0% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00071 | 59.0% | -0.0417% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.27 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **63,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
