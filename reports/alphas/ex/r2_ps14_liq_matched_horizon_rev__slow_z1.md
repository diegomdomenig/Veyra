# r2_ps14_liq_matched_horizon_rev__slow_z1

-Z_1 to t-1 only in the slowest third (plateau).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.81 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.18 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.19 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 14.6% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.40% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.82 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.84 | 0.41 |
| residual Sharpe after momentum and reversal | 0.81 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.82 |
| rank IC x 100 | 0.01 | -0.00 |
| IC t-stat | 0.18 | -0.02 |
| P&L t-stat, gross, unsmoothed | 2.64 | 1.40 |
| Sharpe, gross, best-net half-life | 0.59 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.11 | **0.81** | -0.00 | 0.50 | 0.62 |
| unsmoothed (h0) | 0.84 | 0.46 | 0.02 | 0.29 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.24 | -0.12 | -0.15 | 0.12 | 0.10 | -0.61 | -0.36 | -0.27 | -0.22 | 0.30 | 0.35 | 0.28 | 0.27 | -0.20 | 0.62 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.41 | 0.84 | -15.95% | 17.30% | 137.3% |
| 2 | -3.19 | 1.11 | -7.56% | 9.95% | 79.0% |
| 5 | -1.80 | 1.04 | -4.35% | 6.61% | 52.5% |
| 10 | -1.06 | 1.01 | -2.53% | 4.68% | 37.1% |
| 20 | -0.58 | 0.91 | -1.37% | 3.24% | 25.8% |
| 40 | -0.35 | 0.72 | -0.81% | 2.25% | 17.9% |
| 60 | -0.29 | 0.59 | -0.68% | 1.83% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.10 | -0.11 | -0.05 | 0.05 | 0.00 | 0.01 | -0.11 | 0.01 | 0.08 | 0.04 | 0.01 | -0.04 | -0.04 | 0.04 | 0.03 | 0.00 | -0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.95 | -5.53 | 1.63 | -12.24 | 2.34 | 0.90 |
| 2013 | 0.06 | 2.84 | -6.14 | 2.05 | -15.93 | 1.58 | 0.02 |
| 2014 | 0.02 | 0.98 | -5.51 | 0.44 | -13.57 | 1.78 | 0.17 |
| 2015 | 0.22 | 2.22 | -5.36 | 1.84 | -13.24 | -0.89 | -1.89 |
| 2016 | -0.21 | 0.13 | -6.01 | -0.03 | -12.03 | 2.29 | 0.94 |
| 2017 | 0.11 | 1.11 | -6.47 | 1.17 | -13.65 | -0.34 | -1.56 |
| 2018 | 0.11 | 0.93 | -4.77 | 1.56 | -10.25 | -0.54 | -1.54 |
| 2019 | -0.15 | 0.66 | -6.02 | -0.42 | -12.46 | 1.80 | 0.75 |
| 2020 | -0.01 | 2.01 | 0.20 | 1.43 | -2.64 | 0.17 | -0.22 |
| 2021 | -0.12 | 0.05 | -4.04 | 0.01 | -9.01 | 0.56 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.11

- Top 1% of name-days: 82% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.63% against 2.64%).
- Against the market: long side 1.53% a year (Sharpe 0.54), short side 1.12% (Sharpe 0.32; positive = its names lagged the market); long share 58%. Raw: long 9.40%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.16% | 0.90 | 0.41 |
| mid | 14% | 0.38% | 0.34 | 0.28 |
| high | 42% | 1.09% | 1.11 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.058% | -2.2% | 2007 |
| ROLL@2005-08-10 | ROLL | 0.053% | 2.0% | 2517 |
| ASBC@2004-01-02 | ASB | 0.043% | 1.6% | 2517 |
| VMW@2007-08-14 | VMW | 0.042% | 1.6% | 2517 |
| SC@2014-01-23 | SC | 0.042% | 1.6% | 1675 |
| SPSC@2010-04-22 | SPSC | -0.042% | -1.6% | 1275 |
| MORN@2005-05-03 | MORN | -0.040% | -1.5% | 2517 |
| CEY@2004-01-02 | FIS | 0.039% | 1.5% | 2517 |
| KAMNA@2004-01-02 | KAMN | 0.038% | 1.4% | 2517 |
| MSA@2004-01-02 | MSA | 0.037% | 1.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00409 | 71.5% | 0.2920% | 1.1% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00536 | 33.8% | -0.1812% | -0.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00281 | 62.9% | -0.1770% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00352 | 47.2% | -0.1660% | -0.6% |  |
| 2017-12-01 | EGBN@2004-01-02 | EGBN | 0.00559 | -24.5% | -0.1368% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00323 | 42.1% | -0.1359% | -0.5% |  |
| 2020-03-19 | HIG@2004-01-02 | HIG | 0.00490 | 27.7% | 0.1356% | 0.5% |  |
| 2020-03-24 | PRI@2010-04-01 | PRI | 0.00681 | 17.9% | 0.1222% | 0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00305 | -38.6% | 0.1178% | 0.4% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00352 | 33.0% | 0.1162% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.58% against 1.60%).
- Against the market: long side 0.95% a year (Sharpe 0.32), short side 0.66% (Sharpe 0.19; positive = its names lagged the market); long share 59%. Raw: long 8.83%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.21% | 1.00 | 0.41 |
| mid | -7% | -0.11% | -0.10 | 0.28 |
| high | 31% | 0.49% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.061% | 3.8% | 2206 |
| RP@2010-08-12 | RP | -0.040% | -2.5% | 1176 |
| MORN@2005-05-03 | MORN | -0.038% | -2.4% | 2517 |
| TTEC@2004-01-02 | TTEC | -0.037% | -2.3% | 2154 |
| UAG@2004-01-02 | PAG | 0.036% | 2.3% | 2195 |
| BPFH@2004-01-02 |  | 0.036% | 2.3% | 1822 |
| VMW@2007-08-14 | VMW | 0.036% | 2.2% | 1488 |
| KAMNA@2004-01-02 | KAMN | 0.035% | 2.2% | 2118 |
| BKU@2011-01-28 | BKU | 0.035% | 2.2% | 1937 |
| SFNC@2004-01-02 | SFNC | 0.035% | 2.2% | 1949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00331 | 71.5% | 0.2368% | 1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00192 | 92.6% | -0.1781% | -1.1% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00322 | -48.9% | 0.1573% | 1.0% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | 0.00335 | -45.3% | -0.1519% | -1.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00208 | 65.8% | 0.1368% | 0.9% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00402 | 33.8% | -0.1358% | -0.9% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00382 | -32.9% | 0.1257% | 0.8% |  |
| 2020-03-18 | CWK@2018-08-02 | CWK | -0.00383 | -32.1% | 0.1230% | 0.8% |  |
| 2019-10-30 | VDSI@2004-01-02 | OSPN | 0.00527 | 22.7% | 0.1199% | 0.8% |  |
| 2019-08-09 | CLAC@2015-12-07 | CISN | 0.00368 | -32.5% | -0.1196% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.06 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **10,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
