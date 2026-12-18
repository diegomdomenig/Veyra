# r2_ps18_lowvol_move_rev__slow_mirror_k2

Mirror, k = 2, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.01 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.22 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 16% / 4% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 11.0% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.31% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.99 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.13 | 0.83 |
| residual Sharpe after momentum and reversal | 1.01 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.99 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.11 | 0.99 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.46 |
| Sharpe, gross, best-net half-life | 0.52 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **1.01** | -0.02 | 0.49 | 0.64 |
| unsmoothed (h0) | 1.13 | 0.83 | -0.01 | 0.38 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.24 | -0.14 | -0.13 | 0.11 | 0.09 | -0.64 | -0.33 | -0.27 | -0.22 | 0.31 | 0.36 | 0.28 | 0.27 | -0.21 | 0.63 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.68 | 1.13 | -9.94% | 12.09% | 95.9% |
| 2 | -2.01 | 1.22 | -4.59% | 7.14% | 56.6% |
| 5 | -1.12 | 1.08 | -2.58% | 4.81% | 38.2% |
| 10 | -0.62 | 1.00 | -1.42% | 3.44% | 27.3% |
| 20 | -0.32 | 0.87 | -0.71% | 2.41% | 19.1% |
| 40 | -0.20 | 0.65 | -0.45% | 1.69% | 13.4% |
| 60 | -0.19 | 0.52 | -0.44% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.04 | -0.08 | -0.00 | 0.04 | 0.00 | -0.09 | -0.08 | 0.05 | 0.09 | 0.03 | -0.01 | -0.03 | 0.02 | 0.07 | 0.06 | -0.02 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 2.20 | -3.62 | 2.70 | -7.67 | 2.04 | 0.94 |
| 2013 | -0.07 | 2.77 | -4.05 | 2.32 | -10.34 | 1.22 | -0.03 |
| 2014 | 0.29 | 1.34 | -3.54 | 1.38 | -7.50 | 1.10 | -0.14 |
| 2015 | 0.12 | 1.57 | -3.89 | 1.45 | -8.72 | -1.16 | -1.94 |
| 2016 | -0.08 | 0.22 | -4.37 | 0.26 | -8.00 | 1.72 | 0.65 |
| 2017 | 0.08 | 1.09 | -4.43 | 1.44 | -8.81 | -0.13 | -1.13 |
| 2018 | 0.05 | 0.88 | -3.57 | 0.75 | -7.30 | -0.65 | -1.47 |
| 2019 | -0.08 | 1.26 | -3.78 | 0.42 | -8.88 | 1.99 | 1.17 |
| 2020 | 0.38 | 2.17 | 0.80 | 2.23 | -0.17 | 0.33 | 0.01 |
| 2021 | -0.22 | 0.39 | -2.72 | -0.27 | -6.52 | 0.51 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 71% of the gross P&L (16% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.81% against 2.79%).
- Against the market: long side 1.71% a year (Sharpe 0.60), short side 1.09% (Sharpe 0.31; positive = its names lagged the market); long share 61%. Raw: long 9.59%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.01% | 0.85 | 0.41 |
| mid | 24% | 0.66% | 0.63 | 0.28 |
| high | 40% | 1.13% | 1.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.061% | -2.2% | 2010 |
| ASBC@2004-01-02 | ASB | 0.051% | 1.8% | 2517 |
| COKE@2004-01-02 | COKE | -0.049% | -1.8% | 2409 |
| GBCI@2004-01-02 | GBCI | -0.047% | -1.7% | 2517 |
| SYKE@2004-01-02 |  | 0.040% | 1.4% | 2433 |
| SC@2014-01-23 | SC | 0.039% | 1.4% | 1675 |
| MSA@2004-01-02 | MSA | 0.038% | 1.4% | 2517 |
| FULT@2004-01-02 | FULT | 0.038% | 1.4% | 2517 |
| CEY@2004-01-02 | FIS | 0.037% | 1.3% | 2517 |
| MA@2006-05-25 | MA | 0.036% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00317 | 71.5% | 0.2265% | 0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00285 | 62.9% | -0.1793% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00351 | 47.2% | -0.1656% | -0.6% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00410 | 36.0% | -0.1473% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00343 | 42.1% | -0.1442% | -0.5% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00271 | 51.2% | -0.1389% | -0.5% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.00502 | -24.5% | -0.1229% | -0.4% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00367 | 33.0% | 0.1212% | 0.4% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00319 | -37.9% | 0.1210% | 0.4% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00460 | -25.8% | -0.1186% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.13

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.41% against 2.40%).
- Against the market: long side 1.36% a year (Sharpe 0.46), short side 1.05% (Sharpe 0.30; positive = its names lagged the market); long share 56%. Raw: long 9.23%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.63% | 1.39 | 0.41 |
| mid | 3% | 0.07% | 0.07 | 0.28 |
| high | 29% | 0.70% | 0.74 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.049% | 2.1% | 2206 |
| NSC@2004-01-02 | NSC | 0.043% | 1.8% | 2364 |
| KAMNA@2004-01-02 | KAMN | 0.041% | 1.7% | 2118 |
| MORN@2005-05-03 | MORN | -0.040% | -1.7% | 2517 |
| TDS@2004-01-02 | TDS | 0.039% | 1.6% | 730 |
| BLK@2004-01-02 | BLK | 0.038% | 1.6% | 2517 |
| MINI@2004-01-02 | MINI | -0.038% | -1.6% | 656 |
| CVI@2007-10-23 | CVI | -0.035% | -1.5% | 835 |
| BPFH@2004-01-02 |  | 0.035% | 1.4% | 1822 |
| COKE@2004-01-02 | COKE | -0.034% | -1.4% | 1339 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00272 | 62.9% | -0.1714% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00320 | 47.2% | -0.1509% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00192 | 71.5% | 0.1369% | 0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00329 | -38.6% | 0.1271% | 0.5% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00351 | 36.0% | -0.1263% | -0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00346 | 33.8% | -0.1168% | -0.5% |  |
| 2020-03-09 | HBHC@2004-01-02 | HWC | -0.00490 | -23.9% | 0.1168% | 0.5% |  |
| 2019-10-30 | VDSI@2004-01-02 | OSPN | 0.00509 | 22.7% | 0.1158% | 0.5% |  |
| 2020-11-16 | FBM@2017-02-10 | FBM | -0.00416 | 27.0% | -0.1125% | -0.5% |  |
| 2019-08-09 | CLAC@2015-12-07 | CISN | 0.00344 | -32.5% | -0.1117% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.01 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **19,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
