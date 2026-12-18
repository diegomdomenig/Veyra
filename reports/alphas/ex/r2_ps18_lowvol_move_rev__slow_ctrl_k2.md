# r2_ps18_lowvol_move_rev__slow_ctrl_k2

Plain, k = 2, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.90 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.15 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 16% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.98 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 10.9% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.34% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.92 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.05 | 0.75 |
| residual Sharpe after momentum and reversal | 0.90 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.93 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.51 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.22 |
| Sharpe, gross, best-net half-life | 0.57 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.15 | **0.90** | -0.02 | 0.51 | 0.65 |
| unsmoothed (h0) | 1.05 | 0.72 | -0.01 | 0.39 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.24 | -0.14 | -0.14 | 0.12 | 0.09 | -0.64 | -0.33 | -0.28 | -0.22 | 0.31 | 0.36 | 0.28 | 0.27 | -0.21 | 0.63 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.69 | 1.05 | -10.25% | 12.30% | 97.6% |
| 2 | -1.98 | 1.15 | -4.66% | 7.13% | 56.6% |
| 5 | -1.09 | 1.02 | -2.60% | 4.80% | 38.1% |
| 10 | -0.56 | 0.99 | -1.34% | 3.42% | 27.1% |
| 20 | -0.24 | 0.89 | -0.56% | 2.39% | 18.9% |
| 40 | -0.11 | 0.70 | -0.27% | 1.67% | 13.2% |
| 60 | -0.11 | 0.57 | -0.26% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | 0.04 | -0.10 | -0.01 | 0.02 | 0.01 | -0.07 | -0.08 | 0.04 | 0.08 | 0.05 | -0.04 | -0.06 | 0.01 | 0.08 | 0.06 | -0.01 | -0.05 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.13 | -3.57 | 2.55 | -7.59 | 2.06 | 1.00 |
| 2013 | -0.10 | 2.86 | -3.74 | 2.18 | -10.47 | 1.50 | 0.31 |
| 2014 | 0.23 | 1.16 | -3.61 | 1.15 | -7.56 | 1.40 | 0.21 |
| 2015 | 0.12 | 1.81 | -3.50 | 1.51 | -8.58 | -1.07 | -1.83 |
| 2016 | -0.07 | 0.24 | -4.27 | 0.34 | -7.75 | 2.05 | 1.02 |
| 2017 | 0.00 | 0.93 | -4.44 | 1.26 | -8.87 | -0.05 | -1.01 |
| 2018 | 0.05 | 0.89 | -3.43 | 0.81 | -7.04 | -0.56 | -1.34 |
| 2019 | -0.16 | 0.84 | -4.07 | -0.01 | -9.02 | 1.79 | 1.01 |
| 2020 | 0.37 | 2.10 | 0.79 | 2.27 | -0.10 | 0.30 | -0.01 |
| 2021 | -0.33 | 0.19 | -2.79 | -0.68 | -6.72 | 0.47 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.15

- Top 1% of name-days: 79% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.72% against 2.72%).
- Against the market: long side 1.66% a year (Sharpe 0.58), short side 1.07% (Sharpe 0.30; positive = its names lagged the market); long share 61%. Raw: long 9.53%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.99% | 0.79 | 0.41 |
| mid | 22% | 0.60% | 0.56 | 0.28 |
| high | 41% | 1.12% | 1.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.067% | -2.4% | 2013 |
| ASBC@2004-01-02 | ASB | 0.053% | 2.0% | 2517 |
| COKE@2004-01-02 | COKE | -0.048% | -1.8% | 2408 |
| GBCI@2004-01-02 | GBCI | -0.044% | -1.6% | 2517 |
| SC@2014-01-23 | SC | 0.040% | 1.5% | 1675 |
| JOE@2004-01-02 | JOE | -0.039% | -1.4% | 2401 |
| CEY@2004-01-02 | FIS | 0.038% | 1.4% | 2517 |
| MSA@2004-01-02 | MSA | 0.037% | 1.4% | 2517 |
| FULT@2004-01-02 | FULT | 0.037% | 1.4% | 2517 |
| SYKE@2004-01-02 |  | 0.037% | 1.4% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00349 | 71.5% | 0.2497% | 0.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00307 | 62.9% | -0.1931% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00331 | 47.2% | -0.1562% | -0.6% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00360 | 42.1% | -0.1515% | -0.6% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00291 | 51.2% | -0.1492% | -0.5% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00383 | 36.0% | -0.1378% | -0.5% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00351 | -37.9% | 0.1329% | 0.5% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00497 | -25.8% | -0.1280% | -0.5% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00378 | 33.0% | 0.1247% | 0.5% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.00509 | -24.5% | -0.1245% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.30% against 2.29%).
- Against the market: long side 1.32% a year (Sharpe 0.45), short side 0.99% (Sharpe 0.28; positive = its names lagged the market); long share 57%. Raw: long 9.19%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.56% | 1.26 | 0.41 |
| mid | 1% | 0.02% | 0.02 | 0.28 |
| high | 31% | 0.71% | 0.75 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KAMNA@2004-01-02 | KAMN | 0.049% | 2.1% | 2118 |
| ROLL@2005-08-10 | ROLL | 0.049% | 2.1% | 2206 |
| NSC@2004-01-02 | NSC | 0.046% | 2.0% | 2364 |
| MORN@2005-05-03 | MORN | -0.044% | -1.9% | 2517 |
| MINI@2004-01-02 | MINI | -0.040% | -1.7% | 656 |
| CVI@2007-10-23 | CVI | -0.040% | -1.7% | 835 |
| BPFH@2004-01-02 |  | 0.037% | 1.6% | 1822 |
| TDS@2004-01-02 | TDS | 0.035% | 1.5% | 730 |
| COKE@2004-01-02 | COKE | -0.035% | -1.5% | 1339 |
| RP@2010-08-12 | RP | -0.035% | -1.5% | 1176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00254 | 62.9% | -0.1596% | -0.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00455 | 33.8% | -0.1539% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00311 | 47.2% | -0.1466% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00196 | 71.5% | 0.1399% | 0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00330 | -38.6% | 0.1273% | 0.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00178 | 69.6% | 0.1239% | 0.5% |  |
| 2019-08-09 | CLAC@2015-12-07 | CISN | 0.00377 | -32.5% | -0.1226% | -0.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00185 | 65.8% | 0.1220% | 0.5% |  |
| 2018-02-21 | QUAD@2010-07-06 | QUAD | -0.00450 | 26.2% | -0.1181% | -0.5% |  |
| 2020-03-09 | HBHC@2004-01-02 | HWC | -0.00486 | -23.9% | 0.1159% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.05 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **19,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
