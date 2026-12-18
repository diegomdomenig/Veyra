# r2_ma26_aday_beta_spread__w504_h2

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 504-session window (at least 40 A-days), held over the A-day and the session after it.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 13% / -13% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.45 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.33 | 0.30 |
| residual Sharpe after momentum and reversal | 0.59 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.48 |
| rank IC x 100 | 0.28 | 0.27 |
| IC t-stat | 1.63 | 1.21 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.96 |
| Sharpe, gross, best-net half-life | 0.54 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.20 |
| best-net half-life | 60 | 40 |
| style R² | 0.08 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.59** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.33 | 0.38 | -0.04 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | -0.10 | -0.03 | 0.08 | -0.19 | 0.01 | 0.05 | 0.02 | 0.02 | 0.01 | -0.00 | -0.04 | -0.01 | -0.16 | 0.08 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.65 | 0.33 | -2.55% | 2.78% | 22.1% |
| 2 | -1.25 | 0.41 | -1.72% | 2.12% | 16.8% |
| 5 | -0.46 | 0.21 | -0.72% | 0.83% | 6.6% |
| 10 | 0.03 | 0.37 | 0.04% | 0.28% | 2.3% |
| 20 | 0.11 | 0.45 | 0.17% | 0.26% | 2.1% |
| 40 | 0.17 | 0.52 | 0.25% | 0.25% | 2.0% |
| 60 | 0.19 | 0.54 | 0.28% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.21 | 0.01 | 0.17 | 0.34 | 0.06 | -0.06 | 0.11 | 0.04 | -0.13 | 0.10 | 0.54 | 0.58 | 0.12 | -0.06 | 0.29 | 0.39 | -0.03 | -0.03 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.30 | 0.88 | 0.49 | -4.34 | 1.30 | 0.88 |
| 2013 | 0.76 | -0.85 | -1.42 | 0.75 | -4.13 | -0.85 | -1.42 |
| 2014 | 0.28 | 1.03 | 0.60 | 0.19 | -3.73 | 1.03 | 0.60 |
| 2015 | -0.60 | 0.88 | 0.48 | -0.89 | -4.22 | 0.88 | 0.48 |
| 2016 | 0.24 | -0.29 | -0.63 | 0.43 | -2.37 | -0.29 | -0.63 |
| 2017 | 1.04 | -0.27 | -0.67 | 1.40 | -2.27 | -0.27 | -0.67 |
| 2018 | 0.13 | 2.84 | 2.49 | -0.33 | -4.04 | 2.84 | 2.49 |
| 2019 | -0.39 | -0.17 | -0.63 | -1.10 | -4.41 | -0.17 | -0.63 |
| 2020 | 0.75 | 0.88 | 0.60 | 1.35 | -0.32 | 0.88 | 0.60 |
| 2021 | 0.34 | -0.11 | -0.38 | 0.25 | -2.32 | -0.11 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -71% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.79% against 0.78%).
- Against the market: long side 0.67% a year (Sharpe 0.77), short side 0.12% (Sharpe 0.13; positive = its names lagged the market); long share 85%. Raw: long 8.53%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.71% | 0.79 | 0.34 |
| mid | -13% | -0.10% | -0.11 | 0.33 |
| high | 22% | 0.17% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.053% | -6.8% | 440 |
| FLGT@2016-09-29 | FLGT | 0.049% | 6.3% | 441 |
| ALGN@2004-01-02 | ALGN | -0.047% | -6.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.040% | -5.1% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.038% | -4.9% | 334 |
| NVAX@2004-01-02 | NVAX | -0.034% | -4.4% | 974 |
| RUN@2015-08-05 | RUN | 0.032% | 4.1% | 1289 |
| ROP@2004-01-02 | ROP | -0.032% | -4.1% | 2517 |
| TMO@2004-01-02 | TMO | 0.031% | 4.0% | 2517 |
| LYV@2005-12-22 | LYV | 0.031% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00164 | 114.4% | -0.1872% | -2.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00213 | 68.6% | 0.1462% | 1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00119 | 112.2% | 0.1338% | 1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00093 | 120.1% | -0.1115% | -1.4% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | 0.00224 | -46.3% | -0.1037% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1022% | 1.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00118 | 86.9% | 0.1022% | 1.3% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00244 | 41.0% | -0.1000% | -1.3% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00206 | 47.5% | 0.0977% | 1.3% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00188 | 51.3% | -0.0966% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -9% of the gross P&L (12% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.32% against 0.30%).
- Against the market: long side 0.25% a year (Sharpe 0.44), short side 0.04% (Sharpe 0.08; positive = its names lagged the market); long share 85%. Raw: long 1.93%, short -1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.22% | 0.43 | 0.08 |
| mid | 47% | 0.14% | 0.27 | 0.08 |
| high | -22% | -0.06% | -0.17 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MFRM@2011-11-18 |  | -0.021% | -7.1% | 213 |
| EBIX@2004-01-02 | EBIX | -0.015% | -5.1% | 607 |
| SFL@2004-06-17 | SFL | -0.015% | -4.9% | 607 |
| NVAX@2004-01-02 | NVAX | -0.014% | -4.9% | 236 |
| MYOK@2015-10-29 | MYOK | -0.013% | -4.4% | 192 |
| X@2004-01-02 | X | 0.012% | 4.2% | 607 |
| STRP@2013-08-01 | STRP | -0.012% | -4.2% | 133 |
| ANF@2004-01-02 | ANF | -0.012% | -4.2% | 607 |
| LRN@2007-12-13 | LRN | 0.012% | 4.0% | 607 |
| VRX@2004-01-02 | BHC | -0.012% | -4.0% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00194 | 114.4% | -0.2221% | -7.5% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00163 | -52.9% | 0.0861% | 2.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00139 | 54.5% | 0.0756% | 2.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00076 | 99.8% | 0.0755% | 2.6% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | 0.00131 | -57.0% | -0.0749% | -2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00049 | 151.2% | -0.0740% | -2.5% |  |
| 2015-07-29 | CYT@2004-01-02 | CYT | -0.00251 | 27.1% | -0.0678% | -2.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00076 | 86.9% | 0.0659% | 2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00074 | -87.3% | -0.0650% | -2.2% | yes |
| 2016-07-28 | INFN@2007-06-07 | INFN | 0.00184 | -33.6% | -0.0618% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.22 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **64,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
