# r2_ps18_lowvol_move_rev__slow_mirror

PS18 mirror, k = 3, only in PS14's slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.27 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.43 / 1.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.86 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.42 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 11.2% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.21 |
| residual Sharpe after momentum and reversal | 1.27 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 1.43 | 1.20 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 2.68 | 2.54 |
| P&L t-stat, gross, unsmoothed | 3.86 | 3.35 |
| Sharpe, gross, best-net half-life | 0.61 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.27** | 0.00 | 0.41 | 0.54 |
| unsmoothed (h0) | 1.44 | 1.27 | 0.00 | 0.41 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | -0.12 | -0.13 | 0.10 | 0.13 | -0.57 | -0.37 | -0.23 | -0.24 | 0.28 | 0.34 | 0.26 | 0.26 | -0.17 | 0.58 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.42 | 1.44 | -7.15% | 9.91% | 78.6% |
| 2 | -1.51 | 1.22 | -3.32% | 5.74% | 45.6% |
| 5 | -0.85 | 1.04 | -1.88% | 3.94% | 31.2% |
| 10 | -0.44 | 0.97 | -0.96% | 2.84% | 22.5% |
| 20 | -0.20 | 0.83 | -0.43% | 2.00% | 15.9% |
| 40 | -0.13 | 0.61 | -0.30% | 1.41% | 11.2% |
| 60 | -0.15 | 0.46 | -0.35% | 1.17% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.06 | -0.00 | -0.06 | 0.00 | 0.04 | -0.05 | -0.07 | -0.04 | 0.05 | 0.06 | 0.03 | -0.04 | 0.03 | 0.02 | 0.10 | -0.01 | 0.02 | -0.08 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 3.20 | -5.39 | 3.20 | -5.39 | 2.16 | 1.02 |
| 2013 | 0.20 | 3.68 | -6.44 | 3.68 | -6.44 | 1.52 | 0.22 |
| 2014 | 0.28 | 1.28 | -6.08 | 1.28 | -6.08 | 0.82 | -0.40 |
| 2015 | 0.00 | 1.62 | -6.47 | 1.62 | -6.47 | -1.00 | -1.84 |
| 2016 | -0.05 | 0.24 | -6.15 | 0.24 | -6.15 | 1.29 | 0.14 |
| 2017 | 0.22 | 1.44 | -7.16 | 1.44 | -7.16 | 0.13 | -0.95 |
| 2018 | 0.22 | 1.24 | -5.38 | 1.24 | -5.38 | -0.44 | -1.32 |
| 2019 | 0.09 | 1.63 | -6.34 | 1.63 | -6.34 | 2.06 | 1.16 |
| 2020 | 0.33 | 2.30 | 0.22 | 2.30 | 0.22 | 0.39 | 0.05 |
| 2021 | 0.01 | 0.59 | -4.17 | 0.59 | -4.17 | 0.99 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.43 (return a year 3.00% against 3.01%).
- Against the market: long side 1.69% a year (Sharpe 0.57), short side 1.34% (Sharpe 0.38; positive = its names lagged the market); long share 56%. Raw: long 9.56%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.41% | 1.21 | 0.41 |
| mid | 25% | 0.76% | 0.76 | 0.28 |
| high | 28% | 0.83% | 0.89 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SBCF@2004-01-02 | SBCF | 0.048% | 1.6% | 1078 |
| ROLL@2005-08-10 | ROLL | 0.047% | 1.6% | 2206 |
| USM@2004-01-02 | USM | 0.045% | 1.5% | 1833 |
| COKE@2004-01-02 | COKE | -0.043% | -1.4% | 1339 |
| CVI@2007-10-23 | CVI | -0.043% | -1.4% | 835 |
| FULT@2004-01-02 | FULT | 0.041% | 1.4% | 2454 |
| TCB@2004-01-02 |  | 0.040% | 1.3% | 1521 |
| SYKE@2004-01-02 | SYKE | 0.039% | 1.3% | 1763 |
| SLAB@2004-01-02 | SLAB | 0.039% | 1.3% | 999 |
| ITT@2004-01-02 | ITT | 0.037% | 1.2% | 1363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00319 | 92.6% | 0.2956% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00307 | 62.9% | -0.1930% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00250 | 71.5% | 0.1784% | 0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00329 | 47.2% | -0.1553% | -0.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00206 | 65.8% | 0.1354% | 0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00368 | 33.8% | -0.1243% | -0.4% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00291 | 42.1% | -0.1223% | -0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00336 | 36.0% | -0.1208% | -0.4% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00357 | -32.9% | 0.1173% | 0.4% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00329 | -35.0% | -0.1153% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.16 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **19,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
