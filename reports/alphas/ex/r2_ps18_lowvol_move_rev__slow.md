# r2_ps18_lowvol_move_rev__slow

PS18 thin-volume weight, k = 3, only in PS14's slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.00 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.37% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.91 |
| residual Sharpe after momentum and reversal | 0.69 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.90 |
| rank IC x 100 | 0.02 | 0.08 |
| IC t-stat | 0.30 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.52 |
| Sharpe, gross, best-net half-life | 0.61 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.69** | 0.01 | 0.41 | 0.53 |
| unsmoothed (h0) | 1.05 | 0.69 | 0.01 | 0.41 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.22 | -0.12 | -0.15 | 0.12 | 0.10 | -0.62 | -0.32 | -0.28 | -0.21 | 0.30 | 0.35 | 0.27 | 0.26 | -0.20 | 0.59 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.00 | 1.05 | -8.32% | 10.25% | 81.4% |
| 2 | -1.81 | 0.94 | -3.96% | 5.76% | 45.7% |
| 5 | -1.01 | 0.85 | -2.26% | 3.90% | 31.0% |
| 10 | -0.48 | 0.88 | -1.07% | 2.79% | 22.2% |
| 20 | -0.15 | 0.85 | -0.32% | 1.95% | 15.5% |
| 40 | -0.01 | 0.71 | -0.03% | 1.36% | 10.8% |
| 60 | 0.00 | 0.61 | 0.00% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | -0.02 | -0.04 | -0.01 | 0.00 | -0.05 | -0.03 | -0.01 | 0.06 | 0.06 | 0.03 | -0.10 | -0.04 | 0.01 | 0.05 | 0.01 | -0.01 | -0.10 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.26 | -6.49 | 2.26 | -6.49 | 2.51 | 1.51 |
| 2013 | 0.13 | 3.56 | -7.13 | 3.56 | -7.13 | 1.75 | 0.67 |
| 2014 | 0.09 | 0.32 | -7.29 | 0.32 | -7.29 | 2.01 | 0.92 |
| 2015 | 0.04 | 1.71 | -6.74 | 1.71 | -6.74 | -0.98 | -1.71 |
| 2016 | -0.19 | -0.13 | -6.95 | -0.13 | -6.95 | 2.46 | 1.53 |
| 2017 | 0.15 | 0.95 | -7.79 | 0.95 | -7.79 | 0.43 | -0.46 |
| 2018 | 0.06 | 0.59 | -6.29 | 0.59 | -6.29 | -0.58 | -1.28 |
| 2019 | -0.06 | 0.24 | -7.36 | 0.24 | -7.36 | 1.34 | 0.64 |
| 2020 | 0.04 | 2.10 | -0.06 | 2.10 | -0.06 | -0.03 | -0.31 |
| 2021 | -0.23 | 0.21 | -4.54 | 0.21 | -4.54 | 0.63 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 2.17% against 2.18%).
- Against the market: long side 1.32% a year (Sharpe 0.45), short side 0.86% (Sharpe 0.25; positive = its names lagged the market); long share 61%. Raw: long 9.20%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.89% | 0.70 | 0.41 |
| mid | 23% | 0.50% | 0.49 | 0.28 |
| high | 36% | 0.79% | 0.87 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.049% | -2.2% | 835 |
| ROLL@2005-08-10 | ROLL | 0.048% | 2.2% | 2206 |
| ITT@2004-01-02 | ITT | 0.043% | 2.0% | 1363 |
| BLX@2004-01-02 | BLX | 0.042% | 1.9% | 1945 |
| SLAB@2004-01-02 | SLAB | 0.042% | 1.9% | 999 |
| PPC@2009-12-29 | PPC | -0.040% | -1.9% | 824 |
| ASBC@2004-01-02 | ASB | 0.040% | 1.8% | 2285 |
| WFSL@2004-01-02 | WAFD | 0.039% | 1.8% | 2485 |
| MORN@2005-05-03 | MORN | -0.039% | -1.8% | 2517 |
| SBCF@2004-01-02 | SBCF | 0.038% | 1.7% | 1078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00290 | 71.5% | 0.2075% | 1.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00285 | 65.8% | 0.1875% | 0.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00242 | 62.9% | -0.1524% | -0.7% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00330 | 42.1% | -0.1390% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00265 | 47.2% | -0.1249% | -0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00361 | 33.8% | -0.1219% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00132 | 92.6% | 0.1218% | 0.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00171 | 69.6% | 0.1189% | 0.5% |  |
| 2020-03-18 | NANO@2004-01-02 | ONTO | -0.00436 | -26.5% | 0.1157% | 0.5% |  |
| 2014-06-09 | HITT@2005-07-22 | HITT | -0.00403 | 28.6% | -0.1155% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.03 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **19,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
