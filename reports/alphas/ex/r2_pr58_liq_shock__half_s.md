# r2_pr58_liq_shock__half_s

LIQU in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 15% / 40% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.12 |
| residual Sharpe after momentum and reversal | 0.32 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.38 |
| rank IC x 100 | 0.26 | 0.36 |
| IC t-stat | 2.60 | 3.14 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.39 |
| Sharpe, gross, best-net half-life | 0.45 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.76 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.32** | 0.71 | -0.04 | 0.79 |
| unsmoothed (h0) | 0.12 | -0.10 | 0.53 | -0.10 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | 0.18 | 0.02 | -0.02 | 0.05 | 0.82 | 0.03 | 0.33 | 0.23 | -0.32 | -0.37 | -0.29 | -0.31 | 0.27 | 0.76 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.12 | -1.89% | 2.03% | 16.1% |
| 2 | -0.22 | 0.20 | -0.68% | 1.06% | 8.4% |
| 5 | -0.06 | 0.27 | -0.21% | 0.81% | 6.4% |
| 10 | 0.06 | 0.34 | 0.21% | 0.65% | 5.2% |
| 20 | 0.17 | 0.40 | 0.59% | 0.52% | 4.1% |
| 40 | 0.24 | 0.43 | 0.84% | 0.44% | 3.5% |
| 60 | 0.27 | 0.45 | 0.96% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.28 | 0.29 | 0.30 | 0.30 | 0.28 | 0.29 | 0.30 | 0.29 | 0.28 | 0.29 | 0.30 | 0.30 | 0.32 | 0.31 | 0.34 | 0.34 | 0.32 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.43 | -0.70 | -0.57 | -1.56 | -0.43 | -0.70 |
| 2013 | 0.15 | 0.52 | 0.21 | -0.20 | -1.63 | 0.52 | 0.21 |
| 2014 | 0.55 | 0.81 | 0.50 | 1.08 | -0.22 | 0.81 | 0.50 |
| 2015 | 0.78 | 1.54 | 1.37 | 1.06 | 0.39 | 1.54 | 1.37 |
| 2016 | -0.23 | -1.70 | -1.89 | -1.82 | -2.67 | -1.70 | -1.89 |
| 2017 | 0.16 | 1.71 | 1.47 | 1.34 | 0.28 | 1.71 | 1.47 |
| 2018 | 0.19 | 0.84 | 0.61 | 0.28 | -0.79 | 0.84 | 0.61 |
| 2019 | -0.27 | -0.18 | -0.35 | -0.85 | -1.56 | -0.18 | -0.35 |
| 2020 | 0.65 | 0.54 | 0.42 | 0.18 | -0.18 | 0.54 | 0.42 |
| 2021 | 0.56 | 1.35 | 1.15 | 1.07 | 0.14 | 1.35 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -24% of the gross P&L (15% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.53% against 1.61%).
- Against the market: long side 1.08% a year (Sharpe 0.45), short side 0.55% (Sharpe 0.23; positive = its names lagged the market); long share 66%. Raw: long 8.93%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.34% | 0.14 | 0.63 |
| mid | 75% | 1.21% | 0.65 | 0.36 |
| high | 4% | 0.07% | 0.44 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.086% | 5.3% | 564 |
| AXSM@2015-11-19 | AXSM | 0.081% | 5.0% | 694 |
| GPAC@2015-10-29 | PRPL | 0.069% | 4.2% | 441 |
| FLGT@2016-09-29 | FLGT | 0.065% | 4.0% | 441 |
| TROX@2012-06-18 | TROX | 0.062% | 3.8% | 1655 |
| MAXR@2017-10-10 | MAXR | 0.062% | 3.8% | 755 |
| OMI@2004-01-02 | OMI | 0.056% | 3.5% | 2366 |
| SGRY@2015-10-01 | SGRY | 0.055% | 3.4% | 463 |
| FATE@2013-10-01 | FATE | 0.053% | 3.3% | 774 |
| AEGR@2010-10-22 | AEGR | 0.052% | 3.2% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00255 | 151.2% | 0.3851% | 2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00258 | 130.0% | -0.3354% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00192 | 172.2% | 0.3315% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00127 | 230.9% | -0.2924% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00151 | 193.5% | 0.2920% | 1.8% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00353 | -73.9% | -0.2608% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00303 | -81.2% | -0.2463% | -1.5% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00275 | 86.9% | 0.2391% | 1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00220 | 103.9% | 0.2287% | 1.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00262 | 83.4% | 0.2183% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -255% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.46% against 0.39%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side 0.27% (Sharpe 0.11; positive = its names lagged the market); long share 32%. Raw: long 8.00%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.11% | -0.05 | 0.66 |
| mid | 131% | 0.51% | 0.35 | 0.34 |
| high | -2% | -0.01% | -0.44 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | -0.053% | -13.7% | 1834 |
| STRP@2013-08-01 |  | 0.051% | 13.3% | 495 |
| IMGN@2004-01-02 | IMGN | 0.051% | 13.1% | 1485 |
| EROS@2013-11-13 | EROS | -0.050% | -12.9% | 961 |
| MAXR@2017-10-10 | MAXR | 0.048% | 12.4% | 539 |
| RDUS@2014-06-06 | RDUS | -0.048% | -12.4% | 1055 |
| TROX@2012-06-18 | TROX | 0.045% | 11.5% | 1497 |
| MYGN@2004-01-02 | MYGN | -0.041% | -10.7% | 1339 |
| ADPT@2014-06-25 | ADPT | 0.041% | 10.6% | 236 |
| DCPH@2017-09-28 | DCPH | 0.040% | 10.4% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00189 | 193.5% | 0.3648% | 9.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00224 | 151.2% | 0.3394% | 8.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00193 | 171.6% | -0.3316% | -8.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00165 | 172.2% | 0.2845% | 7.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00194 | 114.4% | -0.2222% | -5.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00160 | 130.0% | -0.2083% | -5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00121 | 168.1% | -0.2027% | -5.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00188 | 106.0% | -0.1993% | -5.2% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00245 | 79.9% | 0.1959% | 5.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00264 | 74.1% | 0.1956% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.28 | -0.48 |

## Trials

Trials in this window, every evaluation counted: **36,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
