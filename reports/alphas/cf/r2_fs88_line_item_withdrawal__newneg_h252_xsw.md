# r2_fs88_line_item_withdrawal__newneg_h252_xsw

As __newneg_h252, switch-ins dropped.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.14** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.15 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.02 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 15% / 71% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.75 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 1.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 1.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.90 | 1.00 |
| residual Sharpe after momentum and reversal | 1.15 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 1.19 |
| rank IC x 100 | -0.38 | -0.01 |
| IC t-stat | -1.27 | -0.05 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.45 |
| Sharpe, gross, best-net half-life | 1.14 | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.75 | 0.95 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.14 | **1.15** | -0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.90 | 0.93 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.01 | -0.01 | 0.00 | 0.03 | -0.01 | -0.04 | 0.00 | -0.10 | 0.03 | -0.00 | -0.11 | -0.00 | -0.04 | -0.12 | 0.05 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 0.90 | 0.64% | 0.38% | 3.0% |
| 2 | 0.42 | 0.84 | 0.59% | 0.35% | 2.7% |
| 5 | 0.52 | 0.93 | 0.73% | 0.34% | 2.7% |
| 10 | 0.60 | 1.01 | 0.84% | 0.33% | 2.6% |
| 20 | 0.62 | 1.03 | 0.88% | 0.32% | 2.5% |
| 40 | 0.65 | 1.05 | 0.92% | 0.31% | 2.5% |
| 60 | 0.75 | 1.14 | 1.06% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.35 | -0.34 | -0.30 | -0.27 | -0.30 | -0.28 | -0.25 | -0.24 | -0.26 | -0.22 | -0.19 | -0.17 | -0.14 | -0.18 | -0.16 | -0.18 | -0.14 | -0.16 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.75 | 1.10 | 0.71 | 0.98 | 0.53 | 1.10 | 0.71 |
| 2023 | 0.00 | 1.20 | 0.80 | 0.82 | 0.37 | 1.20 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.14

- Top 1% of name-days: 22% of the gross P&L (15% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.36% against 1.62%).
- Against the market: long side 0.05% a year (Sharpe 0.05), short side 1.56% (Sharpe 0.98; positive = its names lagged the market); long share 3%. Raw: long 0.95%, short 0.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.89% | 0.73 | 0.35 |
| mid | 47% | 0.76% | 0.76 | 0.33 |
| high | -2% | -0.04% | -0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.262% | -16.2% | 501 |
| NVAX@2004-01-02 | NVAX | 0.258% | 15.9% | 501 |
| ARQT@2020-01-31 | ARQT | 0.244% | 15.0% | 251 |
| CDLX@2018-02-09 | CDLX | 0.215% | 13.3% | 293 |
| PSAC@2020-09-02 | FFIE | 0.182% | 11.2% | 20 |
| MGNX@2013-10-10 | MGNX | 0.175% | 10.8% | 104 |
| NVTA@2015-02-12 | NVTA | 0.171% | 10.5% | 104 |
| AVYA@2018-01-17 | AVYA | 0.154% | 9.5% | 104 |
| VTIQ@2018-06-11 | NKLA | 0.150% | 9.2% | 169 |
| WFRD@2021-06-02 | WFRD | -0.137% | -8.4% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00250 | 82.8% | -0.2066% | -6.4% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00257 | 75.9% | -0.1949% | -6.0% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00252 | 65.7% | -0.1658% | -5.1% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.00271 | -59.6% | 0.1615% | 5.0% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00242 | -63.8% | 0.1548% | 4.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00053 | 259.7% | 0.1389% | 4.3% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00254 | -53.4% | 0.1355% | 4.2% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00206 | 65.6% | -0.1348% | -4.2% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00134 | 97.0% | -0.1303% | -4.0% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00245 | 52.0% | -0.1276% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: -43% of the gross P&L (15% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.10% against 1.27%).
- Against the market: long side -0.11% a year (Sharpe -0.10), short side 1.37% (Sharpe 0.84; positive = its names lagged the market); long share -8%. Raw: long 0.79%, short 0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.17% | 0.14 | 0.34 |
| mid | 83% | 1.05% | 0.94 | 0.34 |
| high | 4% | 0.05% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.316% | -25.0% | 210 |
| CDLX@2018-02-09 | CDLX | 0.241% | 19.0% | 293 |
| ARQT@2020-01-31 | ARQT | 0.223% | 17.6% | 251 |
| BBIO@2019-06-27 | BBIO | -0.217% | -17.1% | 501 |
| NVAX@2004-01-02 | NVAX | 0.180% | 14.2% | 501 |
| MGNX@2013-10-10 | MGNX | 0.174% | 13.8% | 104 |
| PSAC@2020-09-02 | FFIE | 0.166% | 13.1% | 20 |
| TGTX@2013-05-30 | TGTX | 0.156% | 12.3% | 416 |
| WFRD@2021-06-02 | WFRD | -0.146% | -11.5% | 397 |
| AVYA@2018-01-17 | AVYA | 0.144% | 11.3% | 104 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00251 | 135.8% | -0.3406% | -13.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00246 | 82.8% | -0.2033% | -8.1% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00226 | 75.9% | -0.1712% | -6.8% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00241 | -63.8% | 0.1539% | 6.1% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00227 | 65.7% | -0.1495% | -5.9% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.00249 | -59.6% | 0.1483% | 5.9% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00201 | 65.6% | -0.1318% | -5.2% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00240 | -53.4% | 0.1280% | 5.1% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00202 | -60.9% | 0.1231% | 4.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00047 | 259.7% | 0.1225% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.87 | -0.08 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **3,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
