# r2_ps18_lowvol_move_rev__1530_slow_ctrl

Plain at 15:30, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.16** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.16 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 16% / 2% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 11.1% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.47% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.90 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.77 |
| residual Sharpe after momentum and reversal | 0.89 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.90 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 2.82 | 2.62 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.38 |
| Sharpe, gross, best-net half-life | 0.72 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.60 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.16 | **0.89** | -0.00 | 0.56 | 0.63 |
| unsmoothed (h0) | 0.98 | 0.62 | 0.02 | 0.43 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | -0.09 | -0.14 | 0.11 | 0.14 | -0.54 | -0.44 | -0.20 | -0.26 | 0.27 | 0.33 | 0.25 | 0.25 | -0.16 | 0.60 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.13 | 0.98 | -8.07% | 10.35% | 82.2% |
| 2 | -1.16 | 1.16 | -3.04% | 5.82% | 46.2% |
| 5 | -0.59 | 1.07 | -1.49% | 3.95% | 31.4% |
| 10 | -0.23 | 1.02 | -0.58% | 2.84% | 22.5% |
| 20 | -0.02 | 0.93 | -0.04% | 2.00% | 15.8% |
| 40 | 0.03 | 0.72 | 0.07% | 1.40% | 11.1% |
| 60 | 0.00 | 0.59 | 0.01% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.08 | 0.03 | -0.03 | -0.04 | -0.01 | 0.00 | -0.01 | -0.07 | -0.02 | 0.05 | 0.07 | 0.04 | -0.07 | 0.03 | 0.02 | 0.06 | -0.01 | -0.01 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.99 | -2.45 | 1.81 | -5.99 | 2.35 | 1.28 |
| 2013 | 0.06 | 2.43 | -2.82 | 0.78 | -8.51 | 1.67 | 0.45 |
| 2014 | 0.28 | 0.82 | -2.90 | 0.64 | -6.04 | 0.99 | -0.16 |
| 2015 | 0.22 | 1.92 | -2.17 | 1.60 | -5.93 | -0.61 | -1.42 |
| 2016 | 0.20 | 0.42 | -2.90 | 0.56 | -5.13 | 1.79 | 0.70 |
| 2017 | 0.35 | 1.16 | -3.12 | 1.59 | -6.02 | 0.05 | -0.99 |
| 2018 | 0.16 | 0.93 | -2.43 | 0.70 | -5.49 | -0.21 | -1.03 |
| 2019 | 0.20 | 1.17 | -2.59 | 0.93 | -5.68 | 1.90 | 1.04 |
| 2020 | 0.67 | 2.33 | 1.37 | 2.38 | 0.69 | 0.64 | 0.33 |
| 2021 | -0.25 | -0.14 | -2.33 | -0.97 | -5.10 | 0.63 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.16

- Top 1% of name-days: 63% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.03% against 3.03%).
- Against the market: long side 1.85% a year (Sharpe 0.65), short side 1.18% (Sharpe 0.33; positive = its names lagged the market); long share 61%. Raw: long 9.73%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.24% | 0.96 | 0.40 |
| mid | 26% | 0.78% | 0.68 | 0.28 |
| high | 33% | 1.01% | 0.92 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.053% | -1.8% | 2014 |
| ASBC@2004-01-02 | ASB | 0.053% | 1.7% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.043% | -1.4% | 1274 |
| CEY@2004-01-02 | FIS | 0.041% | 1.4% | 2517 |
| MORN@2005-05-03 | MORN | -0.041% | -1.3% | 2517 |
| TDS@2004-01-02 | TDS | 0.038% | 1.3% | 2517 |
| USM@2004-01-02 | USM | 0.038% | 1.3% | 2517 |
| COKE@2004-01-02 | COKE | -0.038% | -1.3% | 1234 |
| FULT@2004-01-02 | FULT | 0.037% | 1.2% | 2517 |
| MSA@2004-01-02 | MSA | 0.037% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00367 | 71.5% | 0.2624% | 0.9% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00397 | 47.2% | -0.1873% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00181 | 92.6% | 0.1672% | 0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00472 | 33.8% | -0.1595% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00359 | 42.1% | -0.1509% | -0.5% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00386 | -37.9% | 0.1463% | 0.5% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00275 | 51.2% | -0.1410% | -0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00217 | 62.9% | -0.1368% | -0.5% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00517 | -25.8% | -0.1332% | -0.4% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00434 | 30.3% | -0.1315% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 46% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.51% against 2.54%).
- Against the market: long side 1.43% a year (Sharpe 0.49), short side 1.11% (Sharpe 0.31; positive = its names lagged the market); long share 56%. Raw: long 9.31%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.83% | 1.38 | 0.40 |
| mid | 9% | 0.23% | 0.19 | 0.28 |
| high | 19% | 0.48% | 0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MORN@2005-05-03 | MORN | -0.049% | -1.9% | 2517 |
| HNI@2004-01-02 | HNI | 0.048% | 1.9% | 1865 |
| OTTR@2004-01-02 | OTTR | 0.047% | 1.9% | 2517 |
| TDS@2004-01-02 | TDS | 0.044% | 1.7% | 730 |
| ROP@2004-01-02 | ROP | 0.043% | 1.7% | 2478 |
| SPSC@2010-04-22 | SPSC | -0.042% | -1.7% | 555 |
| CPK@2004-01-02 | CPK | 0.042% | 1.7% | 1380 |
| NSC@2004-01-02 | NSC | 0.042% | 1.7% | 2364 |
| ROLL@2005-08-10 | ROLL | 0.042% | 1.7% | 2206 |
| JJSF@2004-01-02 | JJSF | 0.042% | 1.6% | 2197 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00355 | 92.6% | 0.3292% | 1.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00393 | 47.2% | -0.1855% | -0.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00446 | 33.8% | -0.1508% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00206 | 71.5% | 0.1469% | 0.6% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00384 | -37.9% | 0.1453% | 0.6% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00366 | -38.7% | -0.1416% | -0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00334 | -38.6% | 0.1291% | 0.5% |  |
| 2018-03-23 | GSM@2009-07-30 | GSM | 0.00528 | -23.7% | -0.1248% | -0.5% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00396 | 30.3% | -0.1198% | -0.5% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00463 | -25.8% | -0.1192% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.16 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **20,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
