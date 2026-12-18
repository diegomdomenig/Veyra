# r2_pa27_pci_pairs__blendi_1530

__blend_1530 on names with both readings only.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.77 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 14% / -38% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -0.35% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.56 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.56 |
| residual Sharpe after momentum and reversal | 0.77 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.62 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.09 | 0.05 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.82 |
| Sharpe, gross, best-net half-life | 0.50 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.77** | -0.28 | 0.09 | 0.37 |
| unsmoothed (h0) | 0.32 | 0.29 | -0.04 | 0.40 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.24 | -0.07 | -0.03 | -0.05 | 0.20 | -0.54 | -0.14 | -0.04 | -0.28 | 0.19 | 0.23 | 0.07 | 0.23 | -0.09 | 0.45 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.27 | 0.32 | -6.34% | 6.98% | 55.4% |
| 2 | -1.02 | 0.37 | -2.90% | 3.70% | 29.4% |
| 5 | -0.70 | 0.36 | -1.94% | 2.68% | 21.3% |
| 10 | -1.13 | -0.22 | -2.99% | 2.15% | 17.0% |
| 20 | -0.92 | -0.25 | -2.46% | 1.53% | 12.2% |
| 40 | -0.18 | 0.35 | -0.45% | 1.10% | 8.7% |
| 60 | 0.03 | 0.50 | 0.07% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.22 | -0.26 | -0.28 | -0.18 | -0.20 | 0.15 | 0.09 | 0.12 | 0.11 | 0.17 | 0.06 | 0.07 | -0.08 | -0.36 | -0.34 | -0.36 | -0.52 | -0.46 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | -0.10 | -0.59 | -0.55 | -3.06 | -0.10 | -0.59 |
| 2023 | 0.38 | 1.24 | 0.77 | 1.27 | -1.41 | 1.24 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: 51% of the gross P&L (14% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.73% against 1.25%).
- Against the market: long side 1.61% a year (Sharpe 0.71), short side -0.35% (Sharpe -0.21; positive = its names lagged the market); long share 127%. Raw: long 2.51%, short -1.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | -1.37% | -1.07 | 0.30 |
| mid | 219% | 2.73% | 1.72 | 0.35 |
| high | -9% | -0.12% | -0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBT@2015-08-12 |  | -0.254% | -20.3% | 102 |
| TXG@2019-09-12 | TXG | -0.220% | -17.6% | 432 |
| TPTX@2019-04-17 |  | -0.214% | -17.2% | 143 |
| PACB@2010-10-27 | PACB | -0.214% | -17.1% | 323 |
| PBF@2012-12-13 | PBF | 0.208% | 16.7% | 139 |
| TNDM@2013-11-14 | TNDM | 0.206% | 16.5% | 410 |
| TGI@2004-01-02 | TGI | 0.194% | 15.5% | 390 |
| PTEN@2004-01-02 | PTEN | -0.176% | -14.1% | 248 |
| RIVN@2021-11-10 | RIVN | -0.168% | -13.4% | 219 |
| IMGN@2004-01-02 | IMGN | 0.166% | 13.3% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00447 | 118.4% | -0.5292% | -21.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00419 | 87.5% | -0.3667% | -14.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00193 | 135.8% | 0.2626% | 10.6% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | 0.00692 | 32.9% | 0.2278% | 9.2% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00313 | 60.7% | -0.1899% | -7.6% |  |
| 2022-11-11 | DOCS@2021-06-24 | DOCS | 0.00522 | 32.7% | 0.1709% | 6.9% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | -0.00386 | 41.4% | -0.1598% | -6.4% |  |
| 2023-04-18 | RLAY@2020-07-16 | RLAY | 0.00440 | -36.2% | -0.1592% | -6.4% |  |
| 2022-11-10 | ASTM@2004-01-02 | VCEL | 0.00544 | 27.0% | 0.1467% | 5.9% |  |
| 2023-06-28 | RTP@2020-11-09 | JOBY | -0.00360 | 40.2% | -0.1449% | -5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -61% of the gross P&L (10% of the absolute contributions); top 10 names: 153%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.06% against 0.89%).
- Against the market: long side 1.51% a year (Sharpe 0.50), short side -0.62% (Sharpe -0.24; positive = its names lagged the market); long share 170%. Raw: long 2.44%, short -1.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.33% | -0.21 | 0.31 |
| mid | 24% | 0.21% | 0.12 | 0.33 |
| high | 114% | 1.01% | 0.56 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BIGC@2020-08-05 | BIGC | 0.287% | 32.2% | 399 |
| DDOG@2019-09-19 | DDOG | 0.253% | 28.4% | 456 |
| PINS@2019-04-18 | PINS | 0.222% | 24.9% | 339 |
| PD@2019-04-11 | PD | 0.213% | 23.9% | 315 |
| ARCT@2017-11-16 | ARCT | 0.206% | 23.1% | 210 |
| APPY@2007-08-28 | RIOT | -0.194% | -21.8% | 119 |
| ARGN@2004-01-02 | THRM | 0.194% | 21.8% | 255 |
| AI@2020-12-09 | AI | 0.184% | 20.6% | 456 |
| BILL@2019-12-12 | BILL | -0.181% | -20.3% | 341 |
| SPT@2019-12-13 | SPT | 0.179% | 20.1% | 414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00398 | 87.5% | -0.3484% | -19.7% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00587 | -55.0% | -0.3228% | -18.2% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00641 | -45.7% | -0.2929% | -16.5% |  |
| 2022-02-17 | FSLY@2019-05-17 | FSLY | 0.00738 | -33.6% | -0.2482% | -14.0% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00459 | 49.9% | 0.2290% | 12.9% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00623 | -33.5% | 0.2086% | 11.8% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00411 | 49.2% | 0.2026% | 11.4% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00301 | 65.6% | 0.1973% | 11.2% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00575 | -33.8% | -0.1941% | -11.0% |  |
| 2023-12-01 | PATH@2021-04-21 | PATH | -0.00701 | 26.7% | -0.1872% | -10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.54 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **5,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
