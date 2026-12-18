# r2_ps56_rev_gate_ac_lag__1530_pos_bot

__1530's follow side (rho_1 > 0) within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.00 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1834% / 19% / 436% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -2.95 |
| annual return, net of 5 bps | -2.21% |
| daily turnover | 16.7% |
| cost-model cost a year | 9.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.05% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.13 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | 0.13 |
| residual Sharpe after momentum and reversal | 0.20 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.07 |
| rank IC x 100 | -0.02 | -0.00 |
| IC t-stat | -0.23 | -0.04 |
| P&L t-stat, gross, unsmoothed | -0.09 | 0.43 |
| Sharpe, gross, best-net half-life | 0.04 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **0.20** | 0.37 | -0.34 | 0.41 |
| unsmoothed (h0) | -0.03 | 0.23 | -0.01 | -0.24 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.28 | -0.06 | 0.09 | -0.02 | -0.16 | 0.45 | 0.39 | 0.16 | 0.28 | -0.19 | -0.25 | -0.10 | -0.19 | 0.10 | 0.44 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.22 | -0.03 | -15.13% | 14.78% | 117.3% |
| 2 | -3.47 | -0.46 | -12.15% | 10.27% | 81.5% |
| 5 | -2.68 | -0.56 | -9.16% | 7.01% | 55.6% |
| 10 | -2.13 | -0.54 | -7.06% | 5.01% | 39.8% |
| 20 | -1.54 | -0.38 | -5.01% | 3.53% | 28.0% |
| 40 | -0.95 | -0.11 | -3.11% | 2.52% | 20.0% |
| 60 | -0.67 | 0.04 | -2.21% | 2.11% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.11 | 0.07 | 0.05 | 0.22 | 0.09 | 0.04 | 0.07 | 0.08 | 0.04 | 0.04 | -0.13 | 0.02 | -0.03 | 0.00 | 0.07 | 0.03 | 0.00 | 0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 0.32 | -0.64 | 0.60 | -7.64 | 0.32 | -0.64 |
| 2013 | 0.17 | 0.72 | -0.32 | 0.70 | -7.86 | 0.72 | -0.32 |
| 2014 | -0.18 | 1.38 | 0.79 | 1.35 | -5.68 | 1.38 | 0.79 |
| 2015 | -0.30 | 0.88 | 0.20 | 0.64 | -5.77 | 0.88 | 0.20 |
| 2016 | -0.35 | -0.55 | -1.51 | -2.73 | -9.19 | -0.55 | -1.51 |
| 2017 | -0.02 | -0.42 | -1.32 | -0.25 | -7.39 | -0.42 | -1.32 |
| 2018 | 0.13 | 0.56 | -0.44 | -0.29 | -7.45 | 0.56 | -0.44 |
| 2019 | 0.32 | -0.64 | -1.43 | 2.54 | -4.08 | -0.64 | -1.43 |
| 2020 | -0.17 | -0.70 | -1.10 | -0.48 | -2.93 | -0.70 | -1.10 |
| 2021 | -0.23 | -0.74 | -1.53 | -0.92 | -5.87 | -0.74 | -1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: -1834% of the gross P&L (19% of the absolute contributions); top 10 names: 436%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.15%).
- Against the market: long side 0.19% a year (Sharpe 0.09), short side -0.05% (Sharpe -0.02; positive = its names lagged the market); long share 137%. Raw: long 8.07%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -217% | -0.32% | -0.13 | 0.61 |
| mid | 439% | 0.64% | 0.33 | 0.37 |
| high | -122% | -0.18% | -0.43 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.366% | 249.5% | 2013 |
| ALLK@2018-07-19 | ALLK | -0.125% | -85.2% | 609 |
| GPAC@2015-10-29 | PRPL | 0.118% | 80.7% | 441 |
| STRP@2013-08-01 |  | 0.100% | 68.1% | 564 |
| TROX@2012-06-18 | TROX | 0.092% | 63.0% | 1655 |
| INSM@2004-01-02 | INSM | -0.092% | -62.8% | 2054 |
| AMRS@2010-09-28 | AMRS | 0.089% | 60.5% | 295 |
| SM@2004-01-02 | SM | 0.086% | 58.8% | 249 |
| IFRX@2017-11-08 | IFRX | 0.084% | 57.2% | 19 |
| MGNX@2013-10-10 | MGNX | -0.079% | -53.8% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01032 | 281.1% | 2.9001% | 197.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.01369 | 110.5% | -1.5133% | -103.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01471 | 61.6% | 0.9061% | 61.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00963 | -91.8% | 0.8837% | 60.3% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00602 | 109.7% | -0.6608% | -45.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00486 | 119.6% | -0.5810% | -39.6% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01358 | 41.2% | -0.5593% | -38.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00575 | -73.9% | -0.4249% | -29.0% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | -0.00812 | 47.5% | -0.3854% | -26.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00516 | 72.7% | 0.3747% | 25.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -242% of the gross P&L (14% of the absolute contributions); top 10 names: -488%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.35% against -0.09%).
- Against the market: long side 0.19% a year (Sharpe 0.09), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share -203%. Raw: long 8.08%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 445% | -0.42% | -0.20 | 0.65 |
| mid | -345% | 0.33% | 0.22 | 0.35 |
| high | 0% | -0.00% | -0.49 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.108% | -113.8% | 1042 |
| ICPT@2012-10-11 | ICPT | 0.087% | -92.6% | 297 |
| NNBR@2004-02-06 | NNBR | 0.075% | -79.6% | 1152 |
| MGNX@2013-10-10 | MGNX | 0.069% | -73.1% | 1648 |
| NLNK@2011-11-11 | NLNK | 0.068% | -72.0% | 896 |
| ALLK@2018-07-19 | ALLK | -0.067% | 71.1% | 470 |
| OVAS@2013-04-30 | OVAS | 0.066% | -69.4% | 401 |
| SWIR@2004-01-02 | SWIR | -0.065% | 69.0% | 1806 |
| UIS@2004-01-02 | UIS | 0.060% | -63.8% | 2496 |
| AGS@2018-01-26 | AGS | 0.060% | -63.6% | 252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00228 | 281.1% | 0.6411% | -67.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00245 | 230.9% | 0.5662% | -60.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00253 | 168.1% | 0.4261% | -45.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00247 | 119.6% | -0.2958% | 31.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00264 | 110.5% | -0.2914% | 30.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00340 | -81.2% | -0.2764% | 29.3% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00155 | 170.8% | 0.2649% | -28.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00272 | -89.9% | -0.2441% | 25.9% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00214 | 112.4% | 0.2410% | -25.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00272 | -82.8% | -0.2253% | 23.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.01 | -3.02 |

## Trials

Trials in this window, every evaluation counted: **67,335**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
