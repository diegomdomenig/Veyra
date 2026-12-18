# r2_ea2_surp_in_surprise__large

EA2 main score on releases by the more liquid half of the universe (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.87 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.85 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 14% / 78% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 1.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.95 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.10 | 0.09 |
| residual Sharpe after momentum and reversal | 0.87 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.92 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 0.96 | 1.07 |
| P&L t-stat, gross, unsmoothed | 0.15 | 0.14 |
| Sharpe, gross, best-net half-life | 0.88 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.68 |
| best-net half-life | 20 | 60 |
| style R² | 0.26 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.88 | **0.87** | 0.15 | -0.01 | 0.19 |
| unsmoothed (h0) | 0.10 | 0.05 | 0.11 | -0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.14 | 0.02 | 0.06 | 0.00 | -0.23 | 0.39 | 0.06 | -0.20 | 0.20 | -0.01 | -0.04 | -0.04 | -0.02 | 0.07 | 0.26 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.10 | -1.92% | 1.89% | 15.0% |
| 2 | -0.41 | 0.37 | -0.79% | 1.25% | 9.9% |
| 5 | -0.01 | 0.63 | -0.01% | 0.88% | 6.9% |
| 10 | 0.33 | 0.83 | 0.58% | 0.63% | 5.0% |
| 20 | 0.46 | 0.88 | 0.82% | 0.49% | 3.9% |
| 40 | 0.44 | 0.80 | 0.81% | 0.42% | 3.3% |
| 60 | 0.39 | 0.73 | 0.72% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.16 | 0.19 | 0.19 | 0.20 | 0.22 | 0.24 | 0.25 | 0.18 | 0.23 | 0.26 | 0.29 | 0.23 | 0.23 | 0.18 | 0.20 | 0.17 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.21 | 1.79 | 1.35 | 1.16 | 0.10 | 1.79 | 1.35 |
| 2023 | 0.01 | -0.03 | -0.43 | -0.93 | -1.91 | -0.03 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.88

- Top 1% of name-days: 26% of the gross P&L (14% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.48% against 1.56%).
- Against the market: long side 0.55% a year (Sharpe 0.30), short side 1.03% (Sharpe 0.52; positive = its names lagged the market); long share 35%. Raw: long 1.46%, short 0.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.14% | 0.98 | 0.01 |
| mid | -23% | -0.35% | -0.34 | 0.33 |
| high | 113% | 1.77% | 1.12 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.619% | 39.7% | 481 |
| SI@2019-11-07 | SI | 0.204% | 13.1% | 314 |
| APPY@2007-08-28 | RIOT | 0.201% | 12.9% | 419 |
| SBNY@2004-03-23 |  | 0.191% | 12.2% | 314 |
| SEDG@2015-03-26 | SEDG | -0.140% | -9.0% | 501 |
| ASAN@2020-09-30 | ASAN | 0.137% | 8.8% | 501 |
| VRX@2004-01-02 | BHC | 0.137% | 8.8% | 478 |
| PAGS@2018-01-24 | PAGS | -0.132% | -8.4% | 501 |
| AFRM@2021-01-13 | AFRM | 0.131% | 8.4% | 472 |
| CYTK@2004-04-29 | CYTK | -0.129% | -8.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00366 | -55.0% | 0.2011% | 6.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00305 | -57.7% | 0.1762% | 5.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00176 | 82.5% | -0.1455% | -4.7% |  |
| 2022-07-28 | VRX@2004-01-02 | BHC | -0.00344 | -41.2% | 0.1418% | 4.6% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00189 | 69.7% | 0.1317% | 4.2% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | -0.00240 | 54.3% | -0.1307% | -4.2% |  |
| 2022-04-28 | TDOC@2015-07-01 | TDOC | 0.00320 | -40.2% | -0.1283% | -4.1% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00229 | 56.0% | 0.1281% | 4.1% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | 0.00224 | -56.4% | -0.1264% | -4.1% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00293 | -42.2% | 0.1235% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -971% of the gross P&L (13% of the absolute contributions); top 10 names: 609%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.17% against 0.22%).
- Against the market: long side 0.07% a year (Sharpe 0.03), short side 0.20% (Sharpe 0.08; positive = its names lagged the market); long share 26%. Raw: long 0.97%, short -0.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.01% | -0.14 | 0.00 |
| mid | 137% | 0.30% | 0.23 | 0.31 |
| high | -32% | -0.07% | -0.04 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.521% | 239.4% | 329 |
| APPY@2007-08-28 | RIOT | 0.294% | 135.1% | 303 |
| ESTC@2018-10-05 | ESTC | 0.278% | 127.6% | 335 |
| COUP@2016-10-06 | COUP | -0.267% | -122.5% | 193 |
| CHWY@2019-06-14 | CHWY | 0.260% | 119.6% | 337 |
| DNJR@2018-03-20 | BTBT | 0.243% | 111.7% | 21 |
| SNAP@2017-03-02 | SNAP | 0.240% | 110.2% | 336 |
| MRVL@2004-01-02 | MRVL | -0.228% | -104.9% | 336 |
| GME@2004-01-02 | GME | -0.228% | -104.8% | 328 |
| GPS@2004-01-02 | GPS | 0.212% | 97.3% | 338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-25 | BBBY@2004-01-02 | BBBY | -0.01193 | 24.2% | -0.2884% | -66.7% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | -0.00511 | 54.3% | -0.2774% | -64.1% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00362 | 69.7% | 0.2521% | 58.3% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00472 | 49.3% | -0.2330% | -53.9% |  |
| 2023-02-02 | SI@2019-11-07 | SI | -0.00689 | 29.1% | -0.2007% | -46.4% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00379 | 49.2% | 0.1868% | 43.2% |  |
| 2022-07-20 | SI@2019-11-07 | SI | 0.01136 | 16.3% | 0.1851% | 42.8% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.00426 | -43.3% | -0.1846% | -42.7% |  |
| 2022-01-18 | ASAN@2020-09-30 | ASAN | -0.01557 | -11.6% | 0.1803% | 41.7% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.00469 | -38.5% | -0.1802% | -41.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.25 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **1,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
