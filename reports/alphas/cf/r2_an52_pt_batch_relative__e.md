# r2_an52_pt_batch_relative__e

As main with e = dT - gapP (route (c) items: the change in the broker's stated upside since its previous target) in place of dT.

Family AN, catalogue idea AN52; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.17 / -0.61 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.24 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 16% / -126% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.99% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.58 | -0.45 |
| residual Sharpe after momentum and reversal | -0.17 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | 0.19 |
| rank IC x 100 | -0.10 | -0.11 |
| IC t-stat | -1.00 | -0.95 |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.65 |
| Sharpe, gross, best-net half-life | -0.22 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.22 | **-0.17** | -0.16 | 0.06 | 0.19 |
| unsmoothed (h0) | -0.58 | -0.61 | -0.04 | 0.11 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.30 | 0.07 | -0.04 | -0.04 | 0.15 | -0.39 | -0.15 | -0.01 | -0.26 | 0.10 | 0.03 | -0.08 | -0.01 | 0.06 | 0.24 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | -0.58 | -3.20% | 1.50% | 11.9% |
| 2 | -1.24 | -0.66 | -2.98% | 1.13% | 9.0% |
| 5 | -1.15 | -0.65 | -2.71% | 0.93% | 7.4% |
| 10 | -0.97 | -0.54 | -2.26% | 0.76% | 6.1% |
| 20 | -0.79 | -0.41 | -1.78% | 0.62% | 4.9% |
| 40 | -0.73 | -0.38 | -1.58% | 0.51% | 4.1% |
| 60 | -0.58 | -0.22 | -1.16% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.04 | -0.05 | -0.02 | 0.02 | -0.03 | -0.01 | -0.02 | 0.03 | 0.02 | 0.00 | -0.05 | -0.12 | -0.06 | -0.07 | -0.04 | -0.09 | -0.07 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.04 | -1.46 | -1.82 | 0.30 | -0.40 | -1.46 | -1.82 |
| 2023 | -0.24 | 1.18 | 0.81 | -1.50 | -2.19 | 1.18 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.22

- Top 1% of name-days: -34% of the gross P&L (16% of the absolute contributions); top 10 names: -126%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.45% against -0.45%).
- Against the market: long side 0.52% a year (Sharpe 0.19), short side -0.99% (Sharpe -0.43; positive = its names lagged the market); long share -110%. Raw: long 1.43%, short -1.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 256% | -1.14% | -1.13 | 0.17 |
| mid | -41% | 0.18% | 0.16 | 0.31 |
| high | -114% | 0.51% | 0.34 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNA@2020-06-12 | RNA | 0.275% | -61.5% | 210 |
| SI@2019-11-07 | SI | 0.251% | -56.1% | 314 |
| RNG@2013-09-27 | RNG | 0.237% | -52.9% | 501 |
| PTEN@2004-01-02 | PTEN | 0.218% | -48.8% | 501 |
| ENPH@2012-03-30 | ENPH | -0.204% | 45.7% | 486 |
| TWLO@2016-06-23 | TWLO | -0.199% | 44.4% | 501 |
| AI@2020-12-09 | AI | -0.198% | 44.4% | 501 |
| NVDA@2004-01-02 | NVDA | 0.192% | -43.0% | 501 |
| PLTR@2020-09-30 | PLTR | -0.192% | 42.9% | 501 |
| SIVB@2004-01-02 |  | 0.185% | -41.3% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00564 | 58.8% | -0.3319% | 37.3% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00455 | -60.4% | 0.2751% | -31.0% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00451 | -56.7% | -0.2558% | 28.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00264 | 93.9% | -0.2480% | 27.9% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00449 | -55.0% | 0.2467% | -27.8% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00283 | 81.7% | 0.2316% | -26.1% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | 0.00545 | 41.6% | 0.2268% | -25.5% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | 0.00399 | 45.4% | 0.1812% | -20.4% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00358 | -49.9% | -0.1786% | 20.1% |  |
| 2022-03-01 | GDRX@2020-09-23 | GDRX | 0.00389 | -38.9% | -0.1514% | 17.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.58

- Top 1% of name-days: -79% of the gross P&L (14% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -1.12% against -1.45%).
- Against the market: long side 3.62% a year (Sharpe 1.07), short side -5.08% (Sharpe -1.63; positive = its names lagged the market); long share -247%. Raw: long 4.55%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.74% | -0.59 | 0.15 |
| mid | 25% | -0.36% | -0.21 | 0.30 |
| high | 25% | -0.36% | -0.18 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PYPL@2015-07-20 | PYPL | 0.383% | -26.3% | 459 |
| WING@2015-06-12 | WING | -0.342% | 23.5% | 461 |
| BILL@2019-12-12 | BILL | -0.340% | 23.4% | 437 |
| HSAC@2019-06-21 | IMVT | -0.339% | 23.4% | 171 |
| EQT@2004-01-02 | EQT | -0.319% | 21.9% | 455 |
| NET@2019-09-13 | NET | -0.306% | 21.1% | 442 |
| GDRX@2020-09-23 | GDRX | -0.296% | 20.4% | 197 |
| U@2020-09-18 | U | 0.285% | -19.6% | 337 |
| SNAP@2017-03-02 | SNAP | 0.283% | -19.5% | 308 |
| IMGN@2004-01-02 | IMGN | -0.273% | 18.8% | 143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00768 | 97.0% | -0.7452% | 25.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00439 | 135.8% | -0.5954% | 20.6% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00926 | -45.7% | -0.4230% | 14.6% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00640 | -56.7% | -0.3630% | 12.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00582 | 60.7% | 0.3534% | -12.2% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00422 | 81.7% | 0.3444% | -11.9% |  |
| 2022-02-04 | BILL@2019-12-12 | BILL | -0.00836 | 36.1% | -0.3015% | 10.4% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00483 | -50.6% | -0.2445% | 8.5% |  |
| 2022-02-24 | NET@2019-09-13 | NET | -0.01310 | 18.7% | -0.2444% | 8.5% |  |
| 2022-11-04 | TWLO@2016-06-23 | TWLO | -0.00632 | -34.6% | 0.2188% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.06 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **7,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
