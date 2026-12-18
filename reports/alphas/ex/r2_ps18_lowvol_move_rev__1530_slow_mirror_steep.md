# r2_ps18_lowvol_move_rev__1530_slow_mirror_steep

Steeper mirror at 15:30, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.17 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.34 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 3.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 11.5% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.31% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.05 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.16 | 0.91 |
| residual Sharpe after momentum and reversal | 1.17 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.05 |
| rank IC x 100 | 0.24 | 0.28 |
| IC t-stat | 3.56 | 3.48 |
| P&L t-stat, gross, unsmoothed | 3.44 | 2.85 |
| Sharpe, gross, best-net half-life | 0.65 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.59 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.34 | **1.17** | -0.00 | 0.50 | 0.61 |
| unsmoothed (h0) | 1.16 | 0.86 | 0.01 | 0.38 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.29 | -0.10 | -0.12 | 0.09 | 0.15 | -0.53 | -0.44 | -0.19 | -0.26 | 0.27 | 0.33 | 0.24 | 0.25 | -0.15 | 0.59 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.28 | 1.16 | -7.63% | 10.08% | 80.0% |
| 2 | -1.23 | 1.34 | -2.93% | 5.86% | 46.5% |
| 5 | -0.66 | 1.19 | -1.52% | 4.02% | 31.9% |
| 10 | -0.35 | 1.08 | -0.77% | 2.90% | 23.0% |
| 20 | -0.18 | 0.90 | -0.38% | 2.05% | 16.3% |
| 40 | -0.15 | 0.65 | -0.32% | 1.45% | 11.5% |
| 60 | -0.17 | 0.49 | -0.38% | 1.19% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.13 | 0.05 | -0.01 | -0.04 | 0.00 | 0.03 | -0.04 | -0.06 | -0.01 | 0.03 | 0.04 | 0.02 | -0.00 | 0.09 | 0.01 | 0.09 | -0.02 | -0.01 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.44 | -2.26 | 2.41 | -5.82 | 2.34 | 1.16 |
| 2013 | 0.14 | 2.54 | -3.09 | 1.83 | -7.84 | 1.20 | -0.15 |
| 2014 | 0.42 | 1.33 | -2.78 | 1.32 | -6.13 | 0.64 | -0.63 |
| 2015 | 0.30 | 1.71 | -2.82 | 1.72 | -6.23 | -0.77 | -1.67 |
| 2016 | 0.15 | 0.57 | -3.05 | 0.80 | -5.41 | 1.20 | -0.03 |
| 2017 | 0.35 | 1.38 | -3.22 | 1.50 | -6.37 | -0.14 | -1.34 |
| 2018 | 0.12 | 1.10 | -2.55 | 0.78 | -5.87 | -0.38 | -1.31 |
| 2019 | 0.22 | 1.83 | -2.35 | 1.29 | -6.01 | 2.18 | 1.18 |
| 2020 | 0.61 | 2.44 | 1.36 | 2.32 | 0.49 | 0.78 | 0.41 |
| 2021 | -0.21 | 0.04 | -2.47 | -0.80 | -5.48 | 0.59 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.34

- Top 1% of name-days: 55% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.18% against 3.18%).
- Against the market: long side 1.97% a year (Sharpe 0.69), short side 1.21% (Sharpe 0.34; positive = its names lagged the market); long share 62%. Raw: long 9.86%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.21% | 1.06 | 0.40 |
| mid | 32% | 1.01% | 0.95 | 0.28 |
| high | 30% | 0.96% | 0.90 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASBC@2004-01-02 | ASB | 0.054% | 1.7% | 2517 |
| CVI@2007-10-23 | CVI | -0.043% | -1.3% | 2012 |
| USM@2004-01-02 | USM | 0.042% | 1.3% | 2517 |
| SBCF@2004-01-02 | SBCF | 0.041% | 1.3% | 1132 |
| FULT@2004-01-02 | FULT | 0.040% | 1.3% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.038% | -1.2% | 1273 |
| GBCI@2004-01-02 | GBCI | -0.037% | -1.2% | 2517 |
| MA@2006-05-25 | MA | 0.037% | 1.1% | 2517 |
| TDS@2004-01-02 | TDS | 0.034% | 1.1% | 2517 |
| COKE@2004-01-02 | COKE | -0.034% | -1.1% | 1234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00258 | 92.6% | 0.2386% | 0.8% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00295 | 71.5% | 0.2105% | 0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00386 | 47.2% | -0.1822% | -0.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00251 | 62.9% | -0.1579% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00337 | 42.1% | -0.1419% | -0.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00372 | 33.8% | -0.1259% | -0.4% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00327 | -37.9% | 0.1239% | 0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00342 | 36.0% | -0.1229% | -0.4% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00234 | 51.2% | -0.1199% | -0.4% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00460 | -25.8% | -0.1184% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 2.68% against 2.70%).
- Against the market: long side 1.53% a year (Sharpe 0.52), short side 1.17% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 9.41%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.74% | 1.47 | 0.40 |
| mid | 19% | 0.52% | 0.47 | 0.28 |
| high | 17% | 0.45% | 0.44 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HNI@2004-01-02 | HNI | 0.049% | 1.8% | 1865 |
| PFG@2004-01-02 | PFG | 0.047% | 1.7% | 2283 |
| ROP@2004-01-02 | ROP | 0.044% | 1.6% | 2478 |
| SPSC@2010-04-22 | SPSC | -0.041% | -1.5% | 555 |
| RECN@2004-01-02 | RGP | 0.041% | 1.5% | 1186 |
| JJSF@2004-01-02 | JJSF | 0.040% | 1.5% | 2197 |
| OTTR@2004-01-02 | OTTR | 0.039% | 1.5% | 2517 |
| MORN@2005-05-03 | MORN | -0.039% | -1.5% | 2517 |
| TDS@2004-01-02 | TDS | 0.039% | 1.5% | 730 |
| ROLL@2005-08-10 | ROLL | 0.038% | 1.4% | 2206 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00350 | 92.6% | 0.3243% | 1.2% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00361 | 47.2% | -0.1705% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00191 | 71.5% | 0.1365% | 0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00353 | -38.6% | 0.1364% | 0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00216 | 62.9% | -0.1361% | -0.5% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00343 | -37.9% | 0.1299% | 0.5% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00358 | -35.0% | -0.1255% | -0.5% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00371 | 33.0% | 0.1225% | 0.5% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00173 | 69.6% | 0.1204% | 0.4% |  |
| 2016-11-08 | LEAF@2013-10-16 | OMF | 0.00306 | -38.7% | -0.1185% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.23 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **21,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
