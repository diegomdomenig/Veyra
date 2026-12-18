# r2_ma26_aday_beta_spread__w1000_t

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 1,000-session window, the spread over its standard error (t-statistic).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.41 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.17 |
| residual Sharpe after momentum and reversal | 0.64 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.41 |
| rank IC x 100 | 0.46 | 0.28 |
| IC t-stat | 2.06 | 0.99 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.55 |
| Sharpe, gross, best-net half-life | 0.62 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.13 |
| best-net half-life | 60 | 10 |
| style R² | 0.20 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.64** | 0.07 | -0.04 | 0.07 |
| unsmoothed (h0) | 0.44 | 0.46 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.04 | -0.06 | 0.09 | -0.26 | 0.20 | 0.12 | 0.18 | 0.05 | -0.18 | -0.20 | -0.20 | -0.14 | 0.01 | 0.20 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.43 | 0.44 | -2.77% | 2.98% | 23.6% |
| 2 | -1.41 | 0.46 | -1.76% | 2.18% | 17.3% |
| 5 | -0.34 | 0.49 | -0.51% | 1.01% | 8.0% |
| 10 | 0.21 | 0.56 | 0.30% | 0.27% | 2.1% |
| 20 | 0.24 | 0.60 | 0.34% | 0.25% | 2.0% |
| 40 | 0.26 | 0.61 | 0.37% | 0.25% | 2.0% |
| 60 | 0.27 | 0.62 | 0.38% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.50 | 0.11 | 0.38 | 0.09 | 0.49 | 0.25 | 0.47 | 0.32 | 0.28 | 0.05 | 0.35 | 0.68 | 0.47 | 0.42 | 0.28 | 0.42 | 0.16 | 0.06 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.56 | 1.20 | -0.56 | -5.94 | 1.56 | 1.20 |
| 2013 | 0.56 | 0.26 | -0.17 | 0.12 | -5.71 | 0.26 | -0.17 |
| 2014 | 0.00 | 1.61 | 1.22 | -0.12 | -6.29 | 1.61 | 1.22 |
| 2015 | -0.49 | 1.14 | 0.74 | -2.46 | -7.50 | 1.14 | 0.74 |
| 2016 | -0.13 | -1.27 | -1.71 | -0.26 | -4.40 | -1.27 | -1.71 |
| 2017 | 0.31 | -1.12 | -1.56 | 0.19 | -4.76 | -1.12 | -1.56 |
| 2018 | 2.13 | 2.69 | 2.35 | 2.98 | -2.82 | 2.69 | 2.35 |
| 2019 | 0.99 | 0.06 | -0.27 | 1.78 | -5.35 | 0.06 | -0.27 |
| 2020 | 0.91 | 1.24 | 0.94 | 0.89 | -2.12 | 1.24 | 0.94 |
| 2021 | 0.34 | -0.46 | -0.76 | 0.28 | -3.94 | -0.46 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: -41% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.87% against 0.87%).
- Against the market: long side 0.63% a year (Sharpe 0.78), short side 0.24% (Sharpe 0.29; positive = its names lagged the market); long share 72%. Raw: long 8.50%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 0.90% | 0.75 | 0.35 |
| mid | -16% | -0.14% | -0.12 | 0.33 |
| high | 13% | 0.11% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.040% | 4.6% | 441 |
| MPWR@2004-11-19 | MPWR | -0.038% | -4.4% | 2517 |
| POOL@2004-01-02 | POOL | 0.035% | 4.1% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.035% | -4.0% | 440 |
| EXAS@2004-01-02 | EXAS | -0.035% | -4.0% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.035% | -4.0% | 334 |
| PCYC@2004-01-02 |  | 0.034% | 3.9% | 857 |
| GLOB@2014-07-18 | GLOB | 0.033% | 3.8% | 1300 |
| WIX@2013-11-06 | WIX | 0.033% | 3.8% | 1342 |
| LYV@2005-12-22 | LYV | 0.033% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1881% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1769% | -2.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00180 | 87.3% | -0.1575% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00116 | 130.0% | 0.1505% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1440% | 1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00199 | 68.6% | 0.1363% | 1.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00141 | 92.5% | -0.1303% | -1.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00138 | 82.2% | 0.1131% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00099 | 114.4% | -0.1130% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00098 | 112.2% | 0.1099% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -12% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.25% against 0.24%).
- Against the market: long side 0.11% a year (Sharpe 0.32), short side 0.12% (Sharpe 0.45; positive = its names lagged the market); long share 49%. Raw: long 2.20%, short -1.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.14% | 0.43 | 0.04 |
| mid | 47% | 0.11% | 0.35 | 0.04 |
| high | -7% | -0.02% | -0.07 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.013% | -5.5% | 284 |
| GEB@2004-01-02 | INO | -0.012% | -5.0% | 159 |
| CUDA@2013-11-06 |  | 0.011% | 4.6% | 61 |
| LRN@2007-12-13 | LRN | 0.011% | 4.6% | 310 |
| CHRS@2014-11-06 | CHRS | -0.011% | -4.4% | 149 |
| CWEI@2004-01-02 | CWEI | -0.010% | -4.4% | 165 |
| SNCR@2006-06-15 | SNCR | -0.010% | -4.2% | 199 |
| FCX@2004-01-02 | FCX | -0.010% | -4.1% | 308 |
| EGY@2004-07-21 | EGY | 0.010% | 4.1% | 95 |
| SAGE@2014-07-18 | SAGE | 0.010% | 4.1% | 160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00082 | 87.7% | -0.0723% | -3.0% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00115 | -61.9% | -0.0714% | -3.0% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00097 | 61.9% | -0.0601% | -2.5% |  |
| 2019-08-02 | FLDM@2011-02-10 | FLDM | -0.00162 | -33.7% | 0.0546% | 2.3% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00125 | 43.3% | -0.0542% | -2.3% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00150 | 35.9% | -0.0538% | -2.3% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00100 | -53.5% | 0.0536% | 2.2% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00102 | 51.7% | 0.0527% | 2.2% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | -0.00093 | 54.8% | -0.0509% | -2.1% |  |
| 2018-04-06 | NLNK@2011-11-11 | NLNK | -0.00117 | -42.6% | 0.0498% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.48 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **63,835**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
