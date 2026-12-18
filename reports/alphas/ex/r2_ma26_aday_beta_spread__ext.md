# r2_ma26_aday_beta_spread__ext

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: PPI and the advance GDP estimate added to the A-days, in the beta and as eves.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 13% / -24% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.31 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.19 | -0.08 |
| residual Sharpe after momentum and reversal | 0.18 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.30 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 1.06 | 0.92 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.24 |
| Sharpe, gross, best-net half-life | 0.17 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.18** | 0.05 | -0.03 | 0.04 |
| unsmoothed (h0) | -0.19 | -0.15 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.07 | -0.11 | 0.13 | -0.15 | 0.14 | 0.10 | 0.15 | -0.02 | -0.18 | -0.19 | -0.20 | -0.21 | -0.01 | 0.16 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.30 | -0.19 | -3.79% | 3.62% | 28.8% |
| 2 | -1.57 | 0.08 | -1.95% | 1.89% | 15.0% |
| 5 | -0.98 | -0.21 | -1.41% | 0.89% | 7.0% |
| 10 | -0.32 | 0.06 | -0.44% | 0.27% | 2.2% |
| 20 | -0.25 | 0.12 | -0.35% | 0.25% | 2.0% |
| 40 | -0.21 | 0.15 | -0.29% | 0.25% | 2.0% |
| 60 | -0.19 | 0.17 | -0.26% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.39 | 0.17 | 0.17 | 0.12 | 0.07 | -0.14 | 0.26 | -0.08 | 0.10 | -0.20 | 0.11 | 0.38 | 0.21 | 0.16 | 0.03 | 0.37 | 0.13 | -0.04 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.99 | 0.61 | -1.40 | -7.26 | 0.99 | 0.61 |
| 2013 | 0.39 | -1.40 | -1.84 | -0.61 | -7.00 | -1.40 | -1.84 |
| 2014 | -0.34 | 1.55 | 1.10 | -1.07 | -6.20 | 1.55 | 1.10 |
| 2015 | -0.22 | 1.06 | 0.67 | -1.14 | -7.78 | 1.06 | 0.67 |
| 2016 | 0.06 | -1.30 | -1.69 | -0.71 | -4.94 | -1.30 | -1.69 |
| 2017 | 0.48 | -1.01 | -1.44 | 0.17 | -5.90 | -1.01 | -1.44 |
| 2018 | 1.56 | 2.63 | 2.30 | 2.02 | -3.02 | 2.63 | 2.30 |
| 2019 | -0.06 | -0.36 | -0.71 | -0.40 | -7.04 | -0.36 | -0.71 |
| 2020 | 0.26 | 1.23 | 0.93 | 0.56 | -2.60 | 1.23 | 0.93 |
| 2021 | -0.09 | -2.41 | -2.76 | -0.78 | -5.63 | -2.41 | -2.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: -106% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.26% against 0.24%).
- Against the market: long side 0.44% a year (Sharpe 0.49), short side -0.20% (Sharpe -0.24; positive = its names lagged the market); long share 181%. Raw: long 8.31%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 270% | 0.65% | 0.65 | 0.35 |
| mid | -233% | -0.56% | -0.46 | 0.33 |
| high | 63% | 0.15% | 0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| POOL@2004-01-02 | POOL | 0.051% | 21.5% | 2517 |
| SGRY@2015-10-01 | SGRY | 0.044% | 18.4% | 461 |
| BLNK@2018-02-14 | BLNK | -0.043% | -17.8% | 334 |
| SGMS@2004-01-02 | SGMS | 0.042% | 17.7% | 2517 |
| GEB@2004-01-02 | INO | -0.042% | -17.5% | 1303 |
| FLGT@2016-09-29 | FLGT | 0.039% | 16.4% | 441 |
| APPF@2015-06-26 | APPF | -0.039% | -16.4% | 1047 |
| SNPS@2004-01-02 | SNPS | -0.038% | -16.0% | 2517 |
| SPAR@2004-01-02 | SHYF | -0.037% | -15.5% | 441 |
| ROP@2004-01-02 | ROP | -0.036% | -15.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00463 | 41.0% | -0.1896% | -7.9% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00239 | -73.5% | 0.1759% | 7.3% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00416 | 35.9% | -0.1493% | -6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1486% | -6.2% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.00466 | 30.9% | -0.1442% | -6.0% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.00367 | 35.4% | -0.1299% | -5.4% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | -0.00465 | -26.8% | 0.1246% | 5.2% |  |
| 2020-09-28 | GEB@2004-01-02 | INO | -0.00416 | -28.3% | 0.1178% | 4.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00170 | 68.6% | 0.1169% | 4.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1164% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 141% of the gross P&L (12% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.10% against -0.12%).
- Against the market: long side 0.04% a year (Sharpe 0.08), short side -0.15% (Sharpe -0.42; positive = its names lagged the market); long share -33%. Raw: long 1.31%, short -1.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | -0.07% | -0.16 | 0.06 |
| mid | -40% | 0.05% | 0.11 | 0.06 |
| high | 83% | -0.10% | -0.33 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.016% | 13.6% | 309 |
| ERTS@2004-01-02 | EA | -0.015% | 12.9% | 459 |
| SNCR@2006-06-15 | SNCR | -0.013% | 11.6% | 294 |
| SFL@2004-06-17 | SFL | -0.012% | 10.3% | 459 |
| RUN@2015-08-05 | RUN | -0.012% | 10.2% | 211 |
| GMS@2016-05-26 | GMS | 0.011% | -9.8% | 174 |
| MTW@2004-01-02 | MTW | -0.011% | 9.8% | 440 |
| CA@2004-01-02 |  | -0.011% | 9.4% | 316 |
| SODA@2010-11-03 |  | 0.011% | -9.3% | 287 |
| FUL@2004-01-02 | FUL | 0.011% | -9.2% | 459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-04 | EFII@2004-01-02 | EFII | -0.00143 | -45.3% | 0.0650% | -5.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00064 | 101.1% | -0.0648% | 5.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00115 | -54.0% | -0.0618% | 5.3% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00130 | 43.3% | -0.0562% | 4.8% |  |
| 2020-03-12 | AER@2006-11-21 | AER | -0.00157 | -32.9% | 0.0517% | -4.5% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00142 | 35.9% | -0.0510% | 4.4% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00110 | 46.3% | 0.0508% | -4.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00053 | 96.0% | -0.0505% | 4.4% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00085 | 59.0% | -0.0502% | 4.3% |  |
| 2021-09-14 | MWK@2019-06-12 | ATER | 0.00126 | -39.0% | -0.0492% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.31 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **63,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
