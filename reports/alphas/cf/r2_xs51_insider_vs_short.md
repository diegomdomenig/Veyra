# r2_xs51_insider_vs_short

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; score rk(INET) (1 + 2 max(SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] (1 + max(SHT, 0)); position inputs where at least half the universe has u (2018 on), flow inputs before (catalogue (a)).

Family XS, catalogue idea XS51; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.51 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 13% / 9% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.74 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 1.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.74 | 0.56 |
| residual Sharpe after momentum and reversal | 1.51 | 1.35 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.43 |
| rank IC x 100 | 0.25 | -0.10 |
| IC t-stat | 1.59 | -0.58 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.91 |
| Sharpe, gross, best-net half-life | 1.10 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.10 | **1.51** | -0.19 | -0.00 | 0.33 |
| unsmoothed (h0) | 0.74 | 1.06 | -0.20 | 0.02 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.07 | -0.17 | -0.03 | -0.03 | 0.15 | -0.53 | -0.07 | -0.17 | -0.13 | 0.27 | 0.25 | 0.10 | 0.27 | -0.14 | 0.45 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.74 | 0.16% | 0.89% | 7.1% |
| 2 | 0.02 | 0.53 | 0.03% | 0.65% | 5.2% |
| 5 | 0.08 | 0.53 | 0.13% | 0.56% | 4.5% |
| 10 | 0.22 | 0.65 | 0.39% | 0.50% | 4.0% |
| 20 | 0.45 | 0.85 | 0.79% | 0.44% | 3.5% |
| 40 | 0.66 | 1.03 | 1.14% | 0.38% | 3.1% |
| 60 | 0.74 | 1.10 | 1.26% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.20 | 0.18 | 0.15 | 0.14 | 0.17 | 0.15 | 0.14 | 0.19 | 0.16 | 0.17 | 0.17 | 0.15 | 0.16 | 0.17 | 0.20 | 0.24 | 0.18 | 0.18 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.58 | 2.07 | 1.71 | 1.38 | 0.78 | 2.07 | 1.71 |
| 2023 | -0.08 | 0.03 | -0.33 | -0.08 | -0.80 | 0.03 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.10

- Top 1% of name-days: 103% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.61% against 1.87%).
- Against the market: long side 0.25% a year (Sharpe 0.24), short side 1.64% (Sharpe 1.43; positive = its names lagged the market); long share 13%. Raw: long 1.15%, short 0.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.94% | 0.96 | 0.32 |
| mid | 31% | 0.58% | 0.59 | 0.33 |
| high | 19% | 0.35% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | -0.172% | -9.2% | 378 |
| OM@2020-09-15 | OM | 0.142% | 7.6% | 147 |
| HSAC@2019-06-21 | IMVT | -0.135% | -7.2% | 249 |
| ARQT@2020-01-31 | ARQT | 0.127% | 6.8% | 251 |
| JWS@2020-07-06 | CANO | -0.117% | -6.2% | 103 |
| EGHT@2004-01-02 | EGHT | 0.114% | 6.1% | 145 |
| QTRX@2017-12-07 | QTRX | 0.109% | 5.8% | 501 |
| MNDL@2013-06-12 | APPS | -0.107% | -5.7% | 461 |
| FLGT@2016-09-29 | FLGT | 0.106% | 5.7% | 501 |
| REAL@2019-06-28 | REAL | 0.102% | 5.5% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00213 | 97.0% | -0.2067% | -5.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00163 | -83.1% | 0.1357% | 3.6% | yes |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00161 | -74.6% | 0.1203% | 3.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00173 | -67.2% | -0.1160% | -3.1% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00183 | -60.9% | 0.1116% | 3.0% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00217 | -49.9% | 0.1085% | 2.9% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00148 | 68.5% | -0.1013% | -2.7% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00083 | 118.4% | -0.0983% | -2.6% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00176 | -54.4% | 0.0958% | 2.6% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00135 | 66.3% | 0.0897% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 111% of the gross P&L (14% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.08% against 1.30%).
- Against the market: long side 0.45% a year (Sharpe 0.44), short side 0.88% (Sharpe 0.73; positive = its names lagged the market); long share 34%. Raw: long 1.35%, short -0.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.42% | 0.44 | 0.31 |
| mid | 44% | 0.57% | 0.66 | 0.33 |
| high | 23% | 0.30% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWST@2018-10-31 | TWST | 0.168% | 12.9% | 501 |
| UPST@2020-12-16 | UPST | -0.132% | -10.2% | 501 |
| TGTX@2013-05-30 | TGTX | 0.130% | 10.0% | 416 |
| CRNCV@2019-09-16 | CRNC | 0.110% | 8.4% | 501 |
| ITEK@2015-02-18 | RCKT | -0.108% | -8.3% | 501 |
| OM@2020-09-15 | OM | 0.104% | 8.0% | 147 |
| REAL@2019-06-28 | REAL | 0.102% | 7.8% | 104 |
| HSAC@2019-06-21 | IMVT | -0.097% | -7.5% | 249 |
| RSVA@2021-01-05 | ENVX | 0.096% | 7.4% | 500 |
| PLL@2020-09-28 | PLL | 0.090% | 6.9% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00149 | 97.0% | -0.1441% | -5.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00157 | -83.1% | 0.1306% | 5.1% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00157 | -80.4% | -0.1264% | -4.9% | yes |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00145 | -74.6% | 0.1082% | 4.2% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00144 | 71.8% | 0.1037% | 4.0% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00144 | 66.3% | 0.0956% | 3.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00133 | -67.2% | -0.0895% | -3.5% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00134 | -62.6% | -0.0841% | -3.3% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00168 | -49.9% | 0.0838% | 3.2% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | -0.00169 | -49.0% | 0.0830% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.34 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **4,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
