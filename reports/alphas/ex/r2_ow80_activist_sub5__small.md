# r2_ow80_activist_sub5__small

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; less liquid half at t - 1 (63-session $ volume).

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 784% / 48% / 619% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0086 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.25 |
| residual Sharpe after momentum and reversal | 0.10 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.07 |
| rank IC x 100 | 0.16 | -0.25 |
| IC t-stat | 0.80 | -1.45 |
| P&L t-stat, gross, unsmoothed | -0.82 | -0.81 |
| Sharpe, gross, best-net half-life | 0.12 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.02 |
| best-net half-life | 60 | 40 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **0.10** | -0.06 | 0.08 | 0.01 |
| unsmoothed (h0) | -0.25 | -0.27 | -0.12 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.03 | 0.03 | 0.03 | 0.03 | -0.06 | -0.04 | -0.00 | 0.02 | 0.02 | 0.07 | 0.06 | 0.07 | 0.01 | 0.02 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.25 | -2.69% | 0.86% | 6.8% |
| 2 | -0.30 | -0.16 | -1.95% | 0.66% | 5.3% |
| 5 | -0.29 | -0.16 | -1.81% | 0.57% | 4.5% |
| 10 | -0.26 | -0.13 | -1.56% | 0.51% | 4.0% |
| 20 | -0.16 | -0.04 | -0.95% | 0.46% | 3.7% |
| 40 | -0.01 | 0.11 | -0.06% | 0.40% | 3.2% |
| 60 | -0.00 | 0.12 | -0.02% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.12 | 0.12 | 0.10 | 0.05 | 0.03 | 0.09 | 0.06 | 0.03 | 0.05 | 0.08 | 0.17 | 0.21 | 0.20 | 0.26 | 0.22 | 0.19 | 0.21 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | 0.08 | -0.02 | -0.98 | -1.12 | 0.08 | -0.02 |
| 2013 | -0.37 | 0.56 | 0.41 | 0.11 | -0.09 | 0.56 | 0.41 |
| 2014 | 0.67 | 0.86 | 0.68 | -0.42 | -0.65 | 0.86 | 0.68 |
| 2015 | 0.61 | -0.48 | -0.61 | 0.25 | 0.07 | -0.48 | -0.61 |
| 2016 | -1.50 | 0.44 | 0.34 | -0.61 | -0.76 | 0.44 | 0.34 |
| 2017 | 0.35 | -0.93 | -1.13 | -0.14 | -0.36 | -0.93 | -1.13 |
| 2018 | 0.14 | -0.48 | -0.63 | -0.66 | -0.85 | -0.48 | -0.63 |
| 2019 | 0.47 | 0.79 | 0.66 | 0.30 | 0.12 | 0.79 | 0.66 |
| 2020 | -0.92 | -0.70 | -0.81 | -0.43 | -0.59 | -0.70 | -0.81 |
| 2021 | 1.34 | 1.28 | 1.14 | 0.24 | 0.08 | 1.28 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: 784% of the gross P&L (48% of the absolute contributions); top 10 names: 619%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.42% against 0.61%).
- Against the market: long side 0.31% a year (Sharpe 0.06), short side 0.30% (Sharpe 0.19; positive = its names lagged the market); long share 51%. Raw: long 8.16%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.09% | -0.02 | 0.44 |
| mid | 215% | 1.30% | 0.33 | 0.39 |
| high | -99% | -0.60% | -0.43 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VG@2006-05-24 | VG | 0.728% | 119.9% | 1490 |
| PETD@2004-01-02 | PDCE | 0.585% | 96.5% | 2517 |
| LAZ@2005-05-05 | LAZ | 0.565% | 93.1% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.504% | 83.1% | 2266 |
| CKP@2004-01-02 |  | 0.501% | 82.6% | 1110 |
| RYAM@2014-06-30 | RYAM | -0.493% | -81.2% | 881 |
| FOE@2004-01-02 | FOE | 0.447% | 73.7% | 2311 |
| HTWR@2009-02-25 |  | 0.359% | 59.1% | 1175 |
| SVMK@2018-09-26 | MNTV | 0.314% | 51.7% | 568 |
| SWC@2004-01-02 |  | 0.244% | 40.2% | 1362 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.04410 | 92.8% | 4.0911% | 67.5% |  |
| 2012-08-17 | CKP@2004-01-02 | CKP | 0.15513 | 21.5% | 3.3381% | 55.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.02550 | 83.9% | 2.1392% | 35.3% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.06977 | 27.0% | 1.8838% | 31.1% |  |
| 2012-03-20 | TNDM@2007-11-02 | IQNT | 0.16013 | 10.8% | 1.7280% | 28.5% |  |
| 2015-08-05 | GLUU@2007-03-22 | GLUU | 0.07889 | -20.6% | -1.6278% | -26.9% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.04712 | -33.7% | -1.5877% | -26.2% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.03521 | -43.6% | -1.5358% | -25.3% |  |
| 2015-04-30 | GLUU@2007-03-22 | GLUU | 0.06020 | 25.2% | 1.5162% | 25.0% |  |
| 2019-08-09 | CUTR@2004-03-31 | CUTR | 0.04278 | 33.9% | 1.4482% | 23.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -98% of the gross P&L (54% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.58% against -1.59%).
- Against the market: long side -1.44% a year (Sharpe -0.22), short side -0.17% (Sharpe -0.08; positive = its names lagged the market); long share 90%. Raw: long 5.88%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 146% | -2.32% | -0.43 | 0.40 |
| mid | -83% | 1.32% | 0.26 | 0.39 |
| high | 37% | -0.59% | -0.37 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRA@2004-01-02 | XPER | -0.846% | 53.2% | 2441 |
| PETD@2004-01-02 | PDCE | 0.632% | -39.8% | 2441 |
| ACHC@2011-11-01 | ACHC | 0.550% | -34.6% | 2204 |
| VG@2006-05-24 | VG | 0.530% | -33.3% | 1490 |
| TEX@2004-01-02 | TEX | -0.515% | 32.4% | 2441 |
| CUTR@2004-03-31 | CUTR | 0.487% | -30.6% | 1007 |
| LAZ@2005-05-05 | LAZ | 0.483% | -30.4% | 2441 |
| LAUR@2017-02-01 | LAUR | -0.464% | 29.2% | 796 |
| UTIW@2004-01-02 |  | 0.453% | -28.5% | 928 |
| RYAM@2014-06-30 | RYAM | -0.435% | 27.4% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-21 | TSRA@2004-01-02 | TSRA | 0.30711 | -14.8% | -4.5544% | 28.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.04318 | 92.8% | 4.0054% | -25.2% |  |
| 2015-04-30 | GLUU@2007-03-22 | GLUU | 0.11388 | 25.2% | 2.8681% | -18.1% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.05728 | -43.6% | -2.4987% | 15.7% |  |
| 2020-03-19 | LAUR@2017-02-01 | LAUR | 0.07174 | 34.0% | 2.4363% | -15.3% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.07198 | -30.6% | -2.2006% | 13.9% |  |
| 2019-08-09 | CUTR@2004-03-31 | CUTR | 0.06397 | 33.9% | 2.1655% | -13.6% |  |
| 2012-11-07 | LAZ@2005-05-05 | LAZ | 0.46439 | -4.5% | -2.1067% | 13.3% |  |
| 2012-07-18 | CKP@2004-01-02 | CKP | 0.33670 | 5.7% | 1.9264% | -12.1% |  |
| 2013-02-22 | CCC@2004-01-02 | CCC | 0.22148 | 8.7% | 1.9236% | -12.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.13 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **71,563**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
