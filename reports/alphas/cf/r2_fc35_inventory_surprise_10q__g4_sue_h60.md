# r2_fc35_inventory_surprise_10q__g4_sue_h60

-(G4(inventory) - G4(revenue_q)) residualised each session (OLS) on eps_sue and revenue_sue (clipped +-6) over eligible names whose 10-Q became usable in the last 63 sessions; DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.31 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.21 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 11% / 27% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.95 |
| Sharpe, net, traded one session later | 0.97 |
| Sharpe, net of the cost model ($100M) | 0.67 |
| annual return, net of 5 bps | 2.47% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 1.96% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.10 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.98 | 0.90 |
| residual Sharpe after momentum and reversal | 1.31 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.09 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 1.76 | 1.54 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.34 |
| Sharpe, gross, best-net half-life | 1.23 | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.95 | 0.85 |
| best-net half-life | 10 | 10 |
| style R² | 0.40 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.23 | **1.31** | 0.24 | -0.05 | 0.25 |
| unsmoothed (h0) | 0.98 | 1.02 | 0.23 | -0.07 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.28 | 0.09 | -0.10 | -0.01 | -0.19 | 0.48 | 0.07 | -0.24 | 0.24 | 0.09 | 0.24 | 0.08 | 0.20 | 0.02 | 0.40 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 0.98 | 1.14% | 1.09% | 8.6% |
| 2 | 0.64 | 1.03 | 1.62% | 0.74% | 5.9% |
| 5 | 0.87 | 1.19 | 2.23% | 0.57% | 4.5% |
| 10 | 0.95 | 1.23 | 2.47% | 0.46% | 3.6% |
| 20 | 0.92 | 1.16 | 2.42% | 0.38% | 3.0% |
| 40 | 0.75 | 0.98 | 2.01% | 0.35% | 2.7% |
| 60 | 0.57 | 0.79 | 1.54% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.24 | 0.24 | 0.29 | 0.26 | 0.24 | 0.25 | 0.25 | 0.25 | 0.28 | 0.27 | 0.27 | 0.25 | 0.26 | 0.25 | 0.22 | 0.21 | 0.17 | 0.18 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.37 | 1.12 | 0.88 | 1.17 | 0.71 | 1.12 | 0.88 |
| 2023 | 0.08 | 1.40 | 1.08 | 0.74 | 0.08 | 1.40 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.23

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 3.11% against 3.17%).
- Against the market: long side 1.24% a year (Sharpe 0.55), short side 1.96% (Sharpe 0.74; positive = its names lagged the market); long share 39%. Raw: long 2.14%, short 1.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.68% | 0.46 | 0.35 |
| mid | 45% | 1.44% | 1.29 | 0.32 |
| high | 33% | 1.05% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OM@2020-09-15 | OM | -0.257% | -8.1% | 147 |
| AMBA@2012-10-10 | AMBA | 0.234% | 7.4% | 501 |
| TMDX@2019-05-02 | TMDX | 0.233% | 7.3% | 501 |
| CUTR@2004-03-31 | CUTR | 0.216% | 6.8% | 461 |
| APLS@2017-11-09 | APLS | 0.208% | 6.5% | 105 |
| PLUG@2004-01-02 | PLUG | 0.199% | 6.3% | 482 |
| CHRS@2014-11-06 | CHRS | 0.196% | 6.2% | 375 |
| SGH@2017-05-24 | SGH | 0.195% | 6.1% | 501 |
| SILK@2019-04-04 | SILK | -0.188% | -5.9% | 501 |
| CROX@2006-02-08 | CROX | -0.187% | -5.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00338 | 68.4% | 0.2313% | 3.7% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00409 | -49.9% | -0.2044% | -3.2% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00208 | -83.1% | 0.1732% | 2.7% | yes |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00338 | -49.0% | -0.1656% | -2.6% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | 0.00380 | 37.5% | 0.1425% | 2.3% |  |
| 2023-05-05 | LASR@2018-04-26 | LASR | 0.00347 | 38.1% | 0.1323% | 2.1% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00287 | -44.3% | 0.1272% | 2.0% |  |
| 2023-08-23 | APLS@2017-11-09 | APLS | 0.00419 | 30.2% | 0.1264% | 2.0% |  |
| 2023-05-12 | FSLR@2006-11-17 | FSLR | 0.00457 | 26.5% | 0.1209% | 1.9% |  |
| 2022-03-02 | JWN@2004-01-02 | JWN | -0.00315 | 37.8% | -0.1192% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: -11% of the gross P&L (10% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.48% against 2.48%).
- Against the market: long side 1.68% a year (Sharpe 0.75), short side 0.82% (Sharpe 0.31; positive = its names lagged the market); long share 67%. Raw: long 2.59%, short -0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.18% | 0.13 | 0.35 |
| mid | 62% | 1.54% | 1.33 | 0.32 |
| high | 30% | 0.75% | 0.62 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TMDX@2019-05-02 | TMDX | 0.313% | 12.6% | 392 |
| OM@2020-09-15 | OM | -0.298% | -12.0% | 143 |
| APLS@2017-11-09 | APLS | 0.234% | 9.5% | 99 |
| CUTR@2004-03-31 | CUTR | 0.192% | 7.7% | 392 |
| CHRS@2014-11-06 | CHRS | 0.188% | 7.6% | 334 |
| CENX@2004-01-02 | CENX | -0.186% | -7.5% | 431 |
| LESL@2020-10-29 | LESL | 0.181% | 7.3% | 404 |
| SGH@2017-05-24 | SGH | 0.173% | 7.0% | 463 |
| TXG@2019-09-12 | TXG | 0.170% | 6.9% | 465 |
| CTLT@2014-07-31 | CTLT | 0.165% | 6.7% | 378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00260 | -83.1% | 0.2157% | 4.4% | yes |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00400 | -49.9% | -0.1995% | -4.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00249 | 68.4% | 0.1701% | 3.5% |  |
| 2023-02-09 | FHC@2007-07-09 | VERU | -0.00720 | -22.6% | 0.1628% | 3.3% |  |
| 2023-02-03 | JWN@2004-01-02 | JWN | 0.00640 | 24.8% | 0.1586% | 3.2% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00316 | -49.0% | -0.1550% | -3.1% |  |
| 2022-02-11 | CRS@2004-01-02 | CRS | 0.00927 | 16.7% | 0.1548% | 3.1% |  |
| 2022-11-09 | GTLS@2006-07-26 | GTLS | 0.00415 | -35.6% | -0.1475% | -3.0% |  |
| 2023-08-23 | APLS@2017-11-09 | APLS | 0.00480 | 30.2% | 0.1449% | 2.9% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | 0.00373 | 37.5% | 0.1398% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.32 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **6,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
