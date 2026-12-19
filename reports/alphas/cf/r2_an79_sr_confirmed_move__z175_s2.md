# r2_an79_sr_confirmed_move__z175_s2

As z2_s2 with |z[d]| >= 1.75.

Family AN, catalogue idea AN79; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.35 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.52 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 17% / -11% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.52 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.52 |
| residual Sharpe after momentum and reversal | 0.35 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.56 |
| rank IC x 100 | 0.31 | 0.47 |
| IC t-stat | 1.81 | 2.08 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.77 |
| Sharpe, gross, best-net half-life | 0.40 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.22 |
| best-net half-life | 5 | 60 |
| style R² | 0.36 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.46 | **0.35** | 0.28 | 0.20 | 0.31 |
| unsmoothed (h0) | 0.44 | 0.31 | 0.29 | 0.27 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.14 | 0.11 | -0.13 | -0.17 | 0.48 | -0.17 | 0.18 | 0.08 | -0.23 | -0.05 | -0.01 | -0.02 | 0.21 | 0.36 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.44 | -1.96% | 3.00% | 23.8% |
| 2 | -0.30 | 0.46 | -0.85% | 1.92% | 15.2% |
| 5 | -0.22 | 0.40 | -0.60% | 1.43% | 11.3% |
| 10 | -0.32 | 0.20 | -0.81% | 1.08% | 8.5% |
| 20 | -0.49 | -0.07 | -1.23% | 0.80% | 6.3% |
| 40 | -0.57 | -0.23 | -1.44% | 0.61% | 4.9% |
| 60 | -0.55 | -0.24 | -1.41% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.25 | 0.26 | 0.21 | 0.27 | 0.15 | 0.14 | 0.19 | 0.21 | 0.26 | 0.23 | 0.26 | 0.23 | 0.24 | 0.18 | 0.09 | -0.01 | -0.07 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.25 | 0.34 | -0.33 | 0.18 | -0.77 | 0.32 | -0.24 |
| 2023 | 0.37 | 0.64 | -0.26 | 0.81 | -0.52 | 0.51 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.46

- Top 1% of name-days: -48% of the gross P&L (17% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.45% against 1.32%).
- Against the market: long side 1.72% a year (Sharpe 0.78), short side -0.40% (Sharpe -0.17; positive = its names lagged the market); long share 131%. Raw: long 2.64%, short -1.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | -1.01% | -0.86 | 0.19 |
| mid | 119% | 1.58% | 1.06 | 0.34 |
| high | 57% | 0.76% | 0.44 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.210% | 15.8% | 314 |
| NVDA@2004-01-02 | NVDA | 0.200% | 15.1% | 501 |
| AFRM@2021-01-13 | AFRM | 0.184% | 13.9% | 497 |
| TPIC@2016-07-22 | TPIC | -0.164% | -12.4% | 439 |
| TSLA@2010-06-29 | TSLA | -0.158% | -11.9% | 501 |
| TRU@2015-06-25 | TRU | -0.152% | -11.5% | 501 |
| PTCT@2013-06-20 | PTCT | 0.145% | 10.9% | 501 |
| AZEK@2020-06-12 | AZEK | -0.140% | -10.6% | 501 |
| IPOE@2020-11-30 | SOFI | -0.135% | -10.2% | 398 |
| DOCU@2018-04-27 | DOCU | -0.133% | -10.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00139 | 165.7% | 0.2305% | 8.8% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00245 | 68.5% | 0.1675% | 6.4% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00209 | 68.4% | 0.1432% | 5.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00163 | 87.5% | -0.1422% | -5.4% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00217 | 60.7% | -0.1315% | -5.0% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00237 | -55.0% | -0.1303% | -5.0% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00287 | 45.4% | -0.1302% | -4.9% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.00421 | 30.0% | -0.1264% | -4.8% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00154 | -80.4% | -0.1238% | -4.7% | yes |
| 2023-03-20 | FRC@2010-12-09 | FRC | -0.00260 | -47.1% | 0.1226% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -172% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.37% against 1.30%).
- Against the market: long side 1.69% a year (Sharpe 0.72), short side -0.40% (Sharpe -0.16; positive = its names lagged the market); long share 131%. Raw: long 2.62%, short -1.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | -0.94% | -0.77 | 0.19 |
| mid | 132% | 1.71% | 1.08 | 0.34 |
| high | 40% | 0.52% | 0.29 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DOCU@2018-04-27 | DOCU | -0.225% | -17.4% | 259 |
| COIN@2021-04-14 | COIN | -0.203% | -15.6% | 251 |
| SI@2019-11-07 | SI | 0.200% | 15.4% | 198 |
| AFRM@2021-01-13 | AFRM | 0.194% | 15.0% | 317 |
| FRC@2010-12-09 |  | 0.194% | 15.0% | 174 |
| W@2014-10-02 | W | 0.180% | 13.9% | 372 |
| U@2020-09-18 | U | -0.167% | -12.9% | 279 |
| YNDX@2011-05-24 |  | -0.165% | -12.7% | 35 |
| NVDA@2004-01-02 | NVDA | 0.162% | 12.5% | 265 |
| AZEK@2020-06-12 | AZEK | -0.147% | -11.4% | 337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00600 | -43.3% | 0.2596% | 10.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00146 | 165.7% | 0.2423% | 9.4% |  |
| 2022-02-28 | YNDX@2011-05-24 |  | 0.00440 | -55.0% | -0.2421% | -9.4% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00369 | 60.7% | -0.2238% | -8.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00321 | 68.5% | 0.2196% | 8.5% |  |
| 2023-01-04 | RSVA@2021-01-05 | ENVX | -0.00406 | -41.0% | 0.1663% | 6.5% |  |
| 2023-05-01 | FRC@2010-12-09 |  | -0.00552 | -30.0% | 0.1657% | 6.4% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.00539 | 30.0% | -0.1618% | -6.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00182 | 87.5% | -0.1593% | -6.2% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00342 | -42.2% | 0.1441% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.13 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **7,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
