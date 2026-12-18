# r2_fc22_profit_crossing__dn_h5

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 5 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.74 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.78 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 27% / 41% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0041 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 0.9% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 1.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.72 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.72 | 0.68 |
| residual Sharpe after momentum and reversal | 0.74 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.70 |
| rank IC x 100 | -0.22 | 0.13 |
| IC t-stat | -0.13 | 0.11 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.62 |
| Sharpe, gross, best-net half-life | 0.79 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.60 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.79 | **0.74** | 0.05 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.72 | 0.72 | 0.01 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | 0.08 | 0.03 | -0.03 | 0.00 | 0.22 | 0.03 | 0.11 | 0.11 | -0.15 | -0.12 | -0.13 | -0.08 | 0.14 | 0.09 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.72 | 0.17% | 0.15% | 1.2% |
| 2 | 0.40 | 0.62 | 0.21% | 0.11% | 0.9% |
| 5 | 0.56 | 0.75 | 0.33% | 0.10% | 0.8% |
| 10 | 0.47 | 0.63 | 0.33% | 0.10% | 0.8% |
| 20 | 0.63 | 0.79 | 0.53% | 0.11% | 0.9% |
| 40 | 0.32 | 0.45 | 0.38% | 0.11% | 0.9% |
| 60 | -0.15 | -0.02 | -0.21% | 0.13% | 1.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | 0.09 | 0.65 | 0.52 | 1.11 | -0.08 | -0.84 | -1.15 | 0.03 | 0.68 | 0.97 | 1.03 | 1.61 | 1.02 | 2.32 | 1.92 | 1.65 | 1.59 | 0.98 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | 1.33 | 1.11 | 0.88 | 0.41 | -0.09 | 1.11 | 0.88 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 1.66 | 1.35 | 0.76 | 1.68 | 0.73 | 1.35 | 0.76 |
| 2019 | 0.12 | 2.37 | 2.19 | 0.14 | -0.28 | 2.37 | 2.19 |
| 2020 | -2.60 | 1.00 | 0.72 | 1.67 | 1.17 | 1.00 | 0.72 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.79

- Top 1% of name-days: 150% of the gross P&L (27% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 0.64% against 0.66%).
- Against the market: long side -0.46% a year (Sharpe -0.53), short side 1.12% (Sharpe 0.77; positive = its names lagged the market); long share -70%. Raw: long -0.00%, short 0.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.17% | 0.37 | 0.03 |
| mid | 24% | 0.16% | 0.36 | 0.03 |
| high | 50% | 0.33% | 0.66 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.040% | 6.0% | 255 |
| WLL@2004-01-02 | WLL | 0.039% | 5.9% | 153 |
| PBI@2004-01-02 | PBI | 0.037% | 5.5% | 129 |
| TDSC@2004-01-02 | DDD | 0.036% | 5.4% | 250 |
| NLS@2004-01-02 | NLS | 0.031% | 4.7% | 84 |
| TTMI@2004-01-02 | TTMI | 0.030% | 4.5% | 255 |
| GHL@2004-05-06 | GHL | 0.029% | 4.5% | 255 |
| BZH@2004-01-02 | BZH | 0.029% | 4.4% | 255 |
| ENPH@2012-03-30 | ENPH | -0.028% | -4.2% | 191 |
| AREX@2007-11-08 | AREX | 0.028% | 4.2% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-11 | ROSE@2006-02-13 | ROSE | -0.01538 | 27.2% | -0.4183% | -6.3% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00488 | 44.1% | -0.2151% | -3.3% |  |
| 2019-05-22 | WLL@2004-01-02 | WLL | -0.01373 | -10.7% | 0.1475% | 2.2% |  |
| 2018-01-29 | MXIM@2004-01-02 | MXIM | -0.01186 | 12.3% | -0.1460% | -2.2% |  |
| 2019-05-21 | VNDA@2006-04-12 | VNDA | -0.01442 | 9.9% | -0.1431% | -2.2% |  |
| 2019-06-07 | AEL@2004-01-02 | AEL | -0.01560 | -9.1% | 0.1419% | 2.2% |  |
| 2018-04-16 | ACIA@2016-05-13 | ACIA | -0.00389 | -36.0% | 0.1398% | 2.1% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | -0.00348 | 37.7% | -0.1311% | -2.0% |  |
| 2019-06-05 | WLL@2004-01-02 | WLL | -0.01504 | -8.6% | 0.1291% | 2.0% |  |
| 2019-05-23 | MTDR@2012-02-02 | MTDR | -0.01362 | -9.4% | 0.1282% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 251% of the gross P&L (35% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.32% against 0.32%).
- Against the market: long side -0.14% a year (Sharpe -0.32), short side 0.46% (Sharpe 0.70; positive = its names lagged the market); long share -43%. Raw: long -0.62%, short 0.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.11% | 0.34 | 0.01 |
| mid | 7% | 0.02% | 0.08 | 0.01 |
| high | 59% | 0.19% | 0.82 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROSE@2006-02-13 | ROSE | -0.042% | -12.9% | 5 |
| GWB@2014-10-15 | GWB | 0.028% | 8.8% | 49 |
| CPE@2004-01-02 | CPE | -0.028% | -8.7% | 32 |
| BZH@2004-01-02 | BZH | 0.024% | 7.5% | 54 |
| KLIC@2004-01-02 | KLIC | 0.021% | 6.5% | 54 |
| CADE@2017-04-13 | CADE | 0.020% | 6.3% | 26 |
| LCC@2005-09-27 | AAL | 0.020% | 6.2% | 54 |
| TALO@2018-05-10 | TALO | -0.018% | -5.5% | 22 |
| GLW@2004-01-02 | GLW | 0.017% | 5.4% | 54 |
| CINF@2004-01-02 | CINF | 0.017% | 5.1% | 54 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-11 | ROSE@2006-02-13 | ROSE | -0.01664 | 27.2% | -0.4526% | -14.1% |  |
| 2018-01-29 | MXIM@2004-01-02 | MXIM | -0.01186 | 12.3% | -0.1460% | -4.5% |  |
| 2018-02-14 | TOWR@2010-10-15 | TOWR | -0.01133 | 12.5% | -0.1410% | -4.4% |  |
| 2018-02-22 | TTS@2012-08-22 | TTS | -0.01169 | -10.1% | 0.1183% | 3.7% |  |
| 2020-05-01 | LCC@2005-09-27 | AAL | -0.00980 | -11.4% | 0.1118% | 3.5% |  |
| 2019-05-07 | BZH@2004-01-02 | BZH | -0.01419 | -7.6% | 0.1082% | 3.4% |  |
| 2020-08-10 | TALO@2018-05-10 | TALO | -0.01239 | 8.3% | -0.1033% | -3.2% |  |
| 2020-05-08 | KOP@2006-02-01 | KOP | -0.00623 | 16.5% | -0.1025% | -3.2% |  |
| 2018-02-14 | MPAA@2007-12-03 | MPAA | -0.01154 | 8.8% | -0.1016% | -3.2% |  |
| 2018-03-01 | TASR@2004-01-02 | AAXN | -0.01180 | 8.2% | -0.0969% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.32 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **68,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
