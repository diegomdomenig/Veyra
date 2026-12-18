# r2_fs88_line_item_withdrawal__newneg_wc

As __newneg, working-capital lines only (receivables, inventory stages, allowance, warranty).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.08** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.07 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 32% / 104% |
| rank IC (1 session ahead), mean | -0.0115 |
| IC information ratio, annualised | -1.50 |
| IC t-stat (Newey-West, 10 lags) | -2.45 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0115 / -1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.87 |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.52 |
| annual return, net of 5 bps | 2.76% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.39% / 4.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | 0.19 |
| residual Sharpe after momentum and reversal | 1.07 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 1.22 |
| rank IC x 100 | -1.15 | -0.40 |
| IC t-stat | -2.45 | -1.15 |
| P&L t-stat, gross, unsmoothed | -0.03 | 0.26 |
| Sharpe, gross, best-net half-life | 1.08 | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 1.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.08 | **1.07** | 0.00 | 0.06 | 0.01 |
| unsmoothed (h0) | -0.02 | -0.03 | 0.00 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.02 | -0.16 | -0.05 | -0.07 | -0.12 | -0.00 | -0.08 | -0.02 | 0.07 | 0.12 | 0.24 | 0.33 | 0.21 | -0.13 | 0.18 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.02 | -1.00% | 0.67% | 5.3% |
| 2 | -0.05 | 0.16 | -0.18% | 0.54% | 4.3% |
| 5 | 0.08 | 0.27 | 0.31% | 0.50% | 4.0% |
| 10 | 0.17 | 0.36 | 0.66% | 0.46% | 3.7% |
| 20 | 0.31 | 0.49 | 1.14% | 0.43% | 3.4% |
| 40 | 0.45 | 0.63 | 1.60% | 0.41% | 3.2% |
| 60 | 0.87 | 1.08 | 2.76% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.15 | -1.02 | -1.04 | -1.07 | -1.02 | -1.06 | -1.07 | -1.06 | -1.06 | -1.05 | -1.01 | -1.05 | -0.98 | -0.88 | -0.93 | -0.89 | -0.96 | -0.92 | -0.87 | -0.94 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.70 | 0.79 | 0.58 | 0.28 | 0.03 | 0.79 | 0.58 |
| 2023 | -0.59 | 1.37 | 1.17 | -0.29 | -0.50 | 1.37 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.08

- Top 1% of name-days: 75% of the gross P&L (32% of the absolute contributions); top 10 names: 104%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.07% against 3.40%).
- Against the market: long side -1.39% a year (Sharpe -0.58), short side 4.79% (Sharpe 1.17; positive = its names lagged the market); long share -41%. Raw: long -0.49%, short 3.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.87% | 0.83 | 0.37 |
| mid | 26% | 0.89% | 0.42 | 0.33 |
| high | 19% | 0.64% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.832% | 24.4% | 104 |
| PSAC@2020-09-02 | FFIE | 0.729% | 21.4% | 20 |
| BBIO@2019-06-27 | BBIO | -0.630% | -18.5% | 501 |
| APPY@2007-08-28 | RIOT | 0.563% | 16.5% | 421 |
| VTIQ@2018-06-11 | NKLA | 0.546% | 16.1% | 169 |
| ARQT@2020-01-31 | ARQT | 0.517% | 15.2% | 251 |
| NVAX@2004-01-02 | NVAX | 0.492% | 14.4% | 501 |
| QURE@2014-02-05 | QURE | 0.480% | 14.1% | 501 |
| YMAB@2018-09-21 | YMAB | 0.442% | 13.0% | 210 |
| IMGN@2004-01-02 | IMGN | -0.430% | -12.6% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00948 | 75.9% | -0.7194% | -10.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00813 | 82.8% | -0.6724% | -9.9% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.01058 | -59.6% | 0.6302% | 9.3% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00936 | -63.8% | 0.5974% | 8.8% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00931 | 52.0% | -0.4841% | -7.2% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00992 | -44.3% | 0.4394% | 6.5% |  |
| 2023-06-21 | QURE@2014-02-05 | QURE | -0.01005 | -40.2% | 0.4043% | 6.0% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00869 | 45.4% | -0.3951% | -5.8% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.00919 | 42.3% | -0.3882% | -5.7% |  |
| 2023-03-07 | CARA@2014-01-31 | CARA | -0.01133 | -33.2% | 0.3766% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -2449% of the gross P&L (40% of the absolute contributions); top 10 names: -3576%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.29% against -0.08%).
- Against the market: long side -1.38% a year (Sharpe -0.55), short side 1.27% (Sharpe 0.27; positive = its names lagged the market); long share 1307%. Raw: long -0.47%, short 0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1478% | -1.12% | -0.38 | 0.37 |
| mid | -940% | 0.71% | 0.29 | 0.33 |
| high | -437% | 0.33% | 0.20 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.883% | -1169.5% | 104 |
| APPY@2007-08-28 | RIOT | 0.847% | -1120.9% | 421 |
| IMGN@2004-01-02 | IMGN | -0.798% | 1057.0% | 210 |
| PSAC@2020-09-02 | FFIE | 0.717% | -948.6% | 20 |
| VTIQ@2018-06-11 | NKLA | 0.619% | -819.7% | 169 |
| BTAI@2018-03-08 | BTAI | -0.481% | 637.0% | 419 |
| BBIO@2019-06-27 | BBIO | -0.481% | 636.6% | 501 |
| MRVI@2020-11-20 | MRVI | 0.479% | -633.5% | 501 |
| GTHX@2017-05-17 | GTHX | 0.466% | -616.8% | 104 |
| BDE@2010-06-11 | CLAR | 0.451% | -597.2% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.01106 | 135.8% | -1.5020% | 1000.1% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | -0.01584 | 54.3% | -0.8608% | 573.2% |  |
| 2022-10-31 | YMAB@2018-09-21 | YMAB | -0.01197 | -59.6% | 0.7128% | -474.6% |  |
| 2023-01-27 | LCID@2021-07-26 | LCID | -0.01592 | 43.0% | -0.6844% | 455.7% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00827 | 75.9% | -0.6269% | 417.4% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.01200 | 52.0% | -0.6238% | 415.4% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00850 | -63.8% | 0.5429% | -361.5% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.01105 | 45.4% | -0.5023% | 334.5% |  |
| 2022-11-28 | AXSM@2015-11-19 | AXSM | -0.01592 | 31.5% | -0.5019% | 334.2% |  |
| 2023-02-16 | FRHC@2019-10-15 | FRHC | -0.02087 | 23.9% | -0.4988% | 332.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.45 | -1.00 | -0.91 |

## Trials

Trials in this window, every evaluation counted: **3,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
