# r2_ea1_surp_firmz__xear

EA1 main score less its cross-sectional fit on the 15:30 announcement reaction (both decayed over 42 sessions): the part of the surprise the first reaction did not price.

Family EA, catalogue idea EA1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.49 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.10 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -395% / 11% / 79% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.53% / 0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.39 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.49 | -0.25 |
| residual Sharpe after momentum and reversal | 0.10 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.58 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.20 | 0.52 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.32 |
| Sharpe, gross, best-net half-life | 0.05 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.15 | **0.10** | 0.04 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.49 | -0.54 | 0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.25 | 0.13 | -0.08 | -0.14 | 0.08 | -0.06 | -0.07 | 0.14 | -0.03 | -0.07 | 0.37 | -0.02 | 0.09 | 0.26 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | -0.49 | -3.19% | 2.08% | 16.5% |
| 2 | -1.39 | -0.43 | -2.28% | 1.33% | 10.5% |
| 5 | -0.95 | -0.20 | -1.46% | 0.90% | 7.1% |
| 10 | -0.55 | 0.03 | -0.84% | 0.63% | 5.0% |
| 20 | -0.32 | 0.15 | -0.50% | 0.48% | 3.8% |
| 40 | -0.31 | 0.08 | -0.52% | 0.41% | 3.2% |
| 60 | -0.31 | 0.05 | -0.53% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.11 | 0.08 | 0.04 | 0.08 | 0.06 | 0.10 | 0.08 | 0.15 | 0.16 | 0.19 | 0.16 | 0.21 | 0.23 | 0.25 | 0.23 | 0.24 | 0.22 | 0.18 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | -0.22 | -0.68 | 0.02 | -1.23 | -0.21 | -0.57 |
| 2023 | 0.08 | 0.56 | 0.08 | -1.08 | -2.46 | 0.35 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.15

- Top 1% of name-days: -395% of the gross P&L (11% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.53% against 0.23%).
- Against the market: long side -0.49% a year (Sharpe -0.41), short side 0.72% (Sharpe 0.50; positive = its names lagged the market); long share -221%. Raw: long 0.42%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 127% | 0.30% | 0.36 | 0.33 |
| mid | -286% | -0.66% | -0.78 | 0.34 |
| high | 258% | 0.60% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.315% | 135.7% | 481 |
| SNTA@2007-02-06 | MDGL | -0.170% | -73.3% | 501 |
| EVA@2015-04-29 | EVA | 0.125% | 53.8% | 375 |
| RETA@2016-05-26 |  | 0.120% | 51.7% | 439 |
| TPIC@2016-07-22 | TPIC | 0.115% | 49.4% | 439 |
| RYTM@2017-10-05 | RYTM | -0.112% | -48.0% | 390 |
| CDXS@2010-04-22 | CDXS | -0.104% | -44.7% | 252 |
| KD@2021-11-04 | KD | -0.101% | -43.4% | 289 |
| IMGN@2004-01-02 | IMGN | -0.098% | -42.0% | 207 |
| PTGX@2016-08-11 | PTGX | 0.092% | 39.6% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00104 | 268.1% | -0.2785% | -60.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00124 | 124.8% | -0.1551% | -33.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00102 | 135.8% | -0.1389% | -30.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00123 | 99.7% | 0.1221% | 26.4% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00101 | 109.2% | -0.1101% | -23.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00105 | 97.0% | -0.1019% | -22.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00049 | 198.9% | 0.0979% | 21.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00137 | -67.2% | 0.0923% | 20.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00107 | 82.5% | -0.0885% | -19.1% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00143 | -55.0% | 0.0787% | 17.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.49

- Top 1% of name-days: 278% of the gross P&L (14% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.52% against -0.87%).
- Against the market: long side -0.77% a year (Sharpe -0.35), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 89%. Raw: long 0.15%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | 0.41% | 0.41 | 0.32 |
| mid | 159% | -1.38% | -1.37 | 0.33 |
| high | -12% | 0.10% | 0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AEHR@2004-01-02 | AEHR | -0.343% | 39.7% | 336 |
| SMTC@2004-01-02 | SMTC | -0.271% | 31.3% | 331 |
| CVNA@2017-04-28 | CVNA | 0.257% | -29.7% | 329 |
| APPY@2007-08-28 | RIOT | 0.213% | -24.6% | 303 |
| SNTA@2007-02-06 | MDGL | -0.169% | 19.6% | 334 |
| PTON@2019-09-26 | PTON | 0.165% | -19.0% | 312 |
| SNAP@2017-03-02 | SNAP | 0.157% | -18.2% | 336 |
| DNJR@2018-03-20 | BTBT | 0.152% | -17.6% | 21 |
| ACCD@2020-07-02 | ACCD | -0.149% | 17.2% | 336 |
| FRC@2010-12-09 |  | -0.145% | 16.8% | 214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00098 | 268.1% | -0.2622% | 15.2% |  |
| 2023-10-19 | SMTC@2004-01-02 | SMTC | 0.01188 | -19.8% | -0.2349% | 13.7% |  |
| 2023-07-13 | VSAT@2004-01-02 | VSAT | -0.00729 | -28.5% | 0.2076% | -12.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00120 | 135.8% | -0.1627% | 9.5% |  |
| 2022-10-14 | NTNX@2016-09-30 | NTNX | 0.00641 | 24.6% | 0.1576% | -9.2% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | -0.00278 | 54.3% | -0.1510% | 8.8% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00371 | 40.7% | -0.1507% | 8.8% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | 0.00317 | 46.5% | 0.1475% | -8.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00116 | 124.8% | -0.1454% | 8.5% |  |
| 2022-01-11 | LGVW@2020-07-13 | BFLY | 0.00699 | 19.5% | 0.1360% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.08 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
