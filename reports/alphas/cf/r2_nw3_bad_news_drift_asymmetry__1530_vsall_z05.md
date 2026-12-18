# r2_nw3_bad_news_drift_asymmetry__1530_vsall_z05

[1530] __1530_vsall with |z1530| >= 0.5.

Family NW, catalogue idea NW3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.43 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.52 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 14% / 57% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0121 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.42% / 1.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.32 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.11 | -0.14 |
| residual Sharpe after momentum and reversal | 0.43 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.32 |
| rank IC x 100 | 0.11 | -0.42 |
| IC t-stat | 0.37 | -1.62 |
| P&L t-stat, gross, unsmoothed | 0.16 | -0.21 |
| Sharpe, gross, best-net half-life | 0.50 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.33 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.50 | **0.43** | 0.08 | 0.08 | 0.06 |
| unsmoothed (h0) | 0.11 | 0.08 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.04 | -0.11 | 0.20 | -0.26 | -0.25 | 0.15 | -0.17 | 0.19 | 0.12 | -0.16 | -0.05 | 0.23 | 0.10 | 0.20 | 0.33 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.11 | -2.77% | 2.74% | 21.8% |
| 2 | -1.21 | -0.08 | -2.25% | 1.86% | 14.7% |
| 5 | -0.89 | 0.04 | -1.60% | 1.42% | 11.3% |
| 10 | -0.44 | 0.29 | -0.79% | 1.06% | 8.4% |
| 20 | -0.10 | 0.45 | -0.18% | 0.77% | 6.1% |
| 40 | 0.08 | 0.50 | 0.16% | 0.57% | 4.5% |
| 60 | 0.04 | 0.40 | 0.09% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.25 | 0.15 | 0.27 | 0.12 | 0.14 | 0.31 | 0.27 | 0.30 | 0.21 | 0.24 | 0.03 | 0.09 | 0.18 | 0.20 | 0.16 | -0.02 | 0.05 | -0.02 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | 0.05 | -0.32 | 0.22 | -1.25 | 0.05 | -0.32 |
| 2023 | 0.55 | 1.11 | 0.63 | -0.00 | -1.42 | 1.11 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.50

- Top 1% of name-days: -11% of the gross P&L (14% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.98% against 0.99%).
- Against the market: long side -0.42% a year (Sharpe -0.41), short side 1.39% (Sharpe 0.90; positive = its names lagged the market); long share -42%. Raw: long 0.49%, short 0.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 1.45% | 1.40 | 0.26 |
| mid | 55% | 0.54% | 0.47 | 0.31 |
| high | -102% | -1.01% | -0.78 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.337% | 34.3% | 20 |
| NAKD@2015-12-18 | CENN | 0.259% | 26.2% | 20 |
| NVAX@2004-01-02 | NVAX | 0.240% | 24.4% | 501 |
| DWAC@2021-09-30 | DWAC | -0.202% | -20.5% | 312 |
| CUTR@2004-03-31 | CUTR | 0.190% | 19.3% | 461 |
| COIN@2021-04-14 | COIN | -0.181% | -18.4% | 438 |
| SMCI@2007-03-29 | SMCI | -0.170% | -17.3% | 376 |
| MAXR@2017-10-10 |  | -0.169% | -17.2% | 355 |
| SI@2019-11-07 | SI | 0.135% | 13.7% | 314 |
| RTP@2020-11-09 | JOBY | 0.121% | 12.3% | 296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00744 | 66.5% | -0.4948% | -25.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00277 | 124.8% | -0.3459% | -17.7% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.00873 | -23.7% | 0.2071% | 10.6% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00599 | 32.0% | -0.1916% | -9.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00068 | 259.7% | 0.1768% | 9.0% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00332 | 50.3% | -0.1670% | -8.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00141 | 118.4% | -0.1668% | -8.5% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.00878 | -18.5% | 0.1627% | 8.3% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.00776 | 19.7% | -0.1526% | -7.8% |  |
| 2022-11-09 | DWAC@2021-09-30 | DWAC | -0.00736 | -19.7% | 0.1449% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -670% of the gross P&L (22% of the absolute contributions); top 10 names: -204%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.49% against 0.22%).
- Against the market: long side -0.56% a year (Sharpe -0.55), short side 0.77% (Sharpe 0.35; positive = its names lagged the market); long share -274%. Raw: long 0.34%, short -0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 723% | 1.61% | 1.48 | 0.24 |
| mid | -518% | -1.16% | -0.85 | 0.31 |
| high | -105% | -0.23% | -0.18 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.372% | -166.8% | 439 |
| AMC@2013-12-18 | AMC | 0.277% | 124.1% | 417 |
| PSAC@2020-09-02 | FFIE | 0.222% | 99.4% | 20 |
| SMCI@2007-03-29 | SMCI | -0.211% | -94.4% | 376 |
| MSTR@2004-01-02 | MSTR | -0.208% | -93.0% | 501 |
| PTIE@2004-01-02 | SAVA | -0.170% | -76.2% | 501 |
| SBNY@2004-03-23 |  | 0.166% | 74.6% | 314 |
| APLS@2017-11-09 | APLS | -0.163% | -72.8% | 501 |
| MRTX@2013-07-15 | MRTX | 0.154% | 69.0% | 501 |
| TALO@2018-05-10 | TALO | -0.152% | -68.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00418 | 198.9% | -0.8315% | -187.4% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00398 | 66.5% | -0.2643% | -59.6% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00441 | -55.0% | 0.2427% | 54.7% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.00489 | 49.2% | -0.2409% | -54.3% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00435 | -55.0% | 0.2394% | 54.0% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.00468 | 49.9% | -0.2336% | -52.7% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00432 | 53.7% | -0.2321% | -52.3% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00421 | 44.6% | -0.1877% | -42.3% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00342 | 52.2% | -0.1786% | -40.3% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.00449 | -38.5% | 0.1728% | 38.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.46 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **3,242**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
