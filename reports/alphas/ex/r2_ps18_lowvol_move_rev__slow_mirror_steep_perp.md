# r2_ps18_lowvol_move_rev__slow_mirror_steep_perp

Steeper mirror clip(1 + 2 av, 0, 3) on av net of the move size, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.46 / 1.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.57 / 1.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.68 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 11.3% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.36 |
| residual Sharpe after momentum and reversal | 1.46 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 1.35 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 3.12 | 3.01 |
| P&L t-stat, gross, unsmoothed | 4.41 | 3.87 |
| Sharpe, gross, best-net half-life | 0.70 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.04 |
| best-net half-life | 40 | 60 |
| style R² | 0.54 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.46** | 0.00 | 0.36 | 0.50 |
| unsmoothed (h0) | 1.59 | 1.46 | 0.00 | 0.36 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.12 | -0.11 | 0.08 | 0.15 | -0.55 | -0.36 | -0.21 | -0.24 | 0.27 | 0.33 | 0.25 | 0.25 | -0.17 | 0.54 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.68 | 1.59 | -6.93% | 9.67% | 76.7% |
| 2 | -1.68 | 1.36 | -3.28% | 5.68% | 45.1% |
| 5 | -0.94 | 1.20 | -1.83% | 3.91% | 31.1% |
| 10 | -0.51 | 1.10 | -0.98% | 2.83% | 22.5% |
| 20 | -0.25 | 0.94 | -0.48% | 2.01% | 15.9% |
| 40 | -0.17 | 0.70 | -0.32% | 1.42% | 11.3% |
| 60 | -0.18 | 0.54 | -0.35% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.08 | -0.01 | -0.04 | -0.01 | 0.06 | -0.05 | -0.03 | 0.00 | 0.04 | 0.04 | 0.02 | 0.02 | 0.07 | 0.02 | 0.06 | -0.01 | -0.00 | -0.08 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 3.03 | -6.30 | 3.03 | -6.30 | 2.18 | 0.91 |
| 2013 | 0.25 | 3.77 | -6.37 | 3.77 | -6.37 | 1.62 | 0.16 |
| 2014 | 0.28 | 1.84 | -6.20 | 1.84 | -6.20 | 0.83 | -0.55 |
| 2015 | 0.10 | 1.51 | -7.15 | 1.51 | -7.15 | -0.98 | -1.93 |
| 2016 | -0.04 | 0.30 | -6.54 | 0.30 | -6.54 | 0.96 | -0.35 |
| 2017 | 0.23 | 1.73 | -7.56 | 1.73 | -7.56 | 0.11 | -1.14 |
| 2018 | 0.15 | 1.43 | -5.93 | 1.43 | -5.93 | -0.41 | -1.49 |
| 2019 | 0.12 | 2.58 | -6.18 | 2.58 | -6.18 | 2.39 | 1.30 |
| 2020 | 0.27 | 2.26 | 0.04 | 2.26 | 0.04 | 0.63 | 0.23 |
| 2021 | 0.09 | 0.87 | -4.76 | 0.87 | -4.76 | 1.32 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 2.98% against 2.99%).
- Against the market: long side 1.66% a year (Sharpe 0.57), short side 1.34% (Sharpe 0.38; positive = its names lagged the market); long share 55%. Raw: long 9.54%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.37% | 1.32 | 0.41 |
| mid | 26% | 0.78% | 0.85 | 0.28 |
| high | 28% | 0.83% | 0.94 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | 0.045% | 1.5% | 1833 |
| ROLL@2005-08-10 | ROLL | 0.045% | 1.5% | 2206 |
| SYKE@2004-01-02 | SYKE | 0.041% | 1.4% | 1763 |
| SEIC@2004-01-02 | SEIC | 0.040% | 1.3% | 2383 |
| TCB@2004-01-02 |  | 0.040% | 1.3% | 1521 |
| SLAB@2004-01-02 | SLAB | 0.039% | 1.3% | 999 |
| FULT@2004-01-02 | FULT | 0.039% | 1.3% | 2454 |
| BAC@2004-01-02 | BAC | -0.038% | -1.3% | 1530 |
| SC@2014-01-23 | SC | 0.037% | 1.2% | 1046 |
| COKE@2004-01-02 | COKE | -0.036% | -1.2% | 1339 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00332 | 92.6% | 0.3076% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00294 | 62.9% | -0.1853% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00341 | 47.2% | -0.1611% | -0.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00216 | 71.5% | 0.1542% | 0.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00192 | 65.8% | 0.1266% | 0.4% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00361 | -32.9% | 0.1186% | 0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00320 | 36.0% | -0.1152% | -0.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00296 | -38.6% | 0.1143% | 0.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00338 | 33.8% | -0.1141% | -0.4% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00311 | -35.0% | -0.1091% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.17 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **20,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
