# r2_ps18_lowvol_move_rev__slow_mirror_rank

Mirror with the rank weight, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.48** |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.47 / 1.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.00 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.50 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 11.3% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.48 | 1.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.48 | 1.25 |
| residual Sharpe after momentum and reversal | 1.32 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.25 |
| rank IC x 100 | 0.15 | 0.21 |
| IC t-stat | 2.47 | 2.62 |
| P&L t-stat, gross, unsmoothed | 4.00 | 3.50 |
| Sharpe, gross, best-net half-life | 0.60 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.57 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.48 | **1.32** | 0.00 | 0.39 | 0.53 |
| unsmoothed (h0) | 1.48 | 1.32 | 0.00 | 0.39 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.12 | -0.13 | 0.09 | 0.14 | -0.57 | -0.37 | -0.22 | -0.24 | 0.28 | 0.34 | 0.26 | 0.26 | -0.17 | 0.57 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.50 | 1.48 | -7.02% | 9.74% | 77.3% |
| 2 | -1.56 | 1.28 | -3.28% | 5.73% | 45.5% |
| 5 | -0.88 | 1.10 | -1.86% | 3.94% | 31.3% |
| 10 | -0.47 | 1.00 | -0.99% | 2.85% | 22.6% |
| 20 | -0.24 | 0.84 | -0.51% | 2.01% | 16.0% |
| 40 | -0.18 | 0.60 | -0.38% | 1.42% | 11.3% |
| 60 | -0.19 | 0.45 | -0.43% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.06 | -0.01 | -0.06 | 0.01 | 0.05 | -0.04 | -0.05 | -0.03 | 0.04 | 0.05 | 0.00 | -0.01 | 0.05 | 0.01 | 0.08 | 0.00 | 0.01 | -0.07 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 3.13 | -5.59 | 3.13 | -5.59 | 2.16 | 0.99 |
| 2013 | 0.18 | 3.51 | -6.67 | 3.51 | -6.67 | 1.40 | 0.05 |
| 2014 | 0.22 | 1.32 | -6.20 | 1.32 | -6.20 | 0.68 | -0.59 |
| 2015 | 0.03 | 1.52 | -6.74 | 1.52 | -6.74 | -1.06 | -1.93 |
| 2016 | -0.03 | 0.18 | -6.27 | 0.18 | -6.27 | 1.14 | -0.06 |
| 2017 | 0.21 | 1.79 | -6.96 | 1.79 | -6.96 | 0.07 | -1.07 |
| 2018 | 0.19 | 1.37 | -5.49 | 1.37 | -5.49 | -0.47 | -1.41 |
| 2019 | 0.03 | 1.92 | -6.31 | 1.92 | -6.31 | 2.21 | 1.26 |
| 2020 | 0.27 | 2.27 | 0.15 | 2.27 | 0.15 | 0.47 | 0.11 |
| 2021 | 0.02 | 0.77 | -4.25 | 0.77 | -4.25 | 1.00 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.48

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 2.96% against 2.97%).
- Against the market: long side 1.66% a year (Sharpe 0.56), short side 1.33% (Sharpe 0.38; positive = its names lagged the market); long share 56%. Raw: long 9.53%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.39% | 1.26 | 0.41 |
| mid | 26% | 0.78% | 0.80 | 0.28 |
| high | 27% | 0.79% | 0.87 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.048% | 1.6% | 2206 |
| SBCF@2004-01-02 | SBCF | 0.045% | 1.5% | 1078 |
| USM@2004-01-02 | USM | 0.044% | 1.5% | 1833 |
| TCB@2004-01-02 |  | 0.043% | 1.4% | 1521 |
| FULT@2004-01-02 | FULT | 0.042% | 1.4% | 2454 |
| COKE@2004-01-02 | COKE | -0.042% | -1.4% | 1339 |
| SYKE@2004-01-02 | SYKE | 0.041% | 1.4% | 1763 |
| CVI@2007-10-23 | CVI | -0.040% | -1.3% | 835 |
| CME@2004-01-02 | CME | -0.037% | -1.2% | 2185 |
| SLAB@2004-01-02 | SLAB | 0.036% | 1.2% | 999 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00310 | 92.6% | 0.2868% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00307 | 62.9% | -0.1933% | -0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00222 | 71.5% | 0.1589% | 0.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00332 | 47.2% | -0.1569% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00287 | 42.1% | -0.1207% | -0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00330 | 36.0% | -0.1188% | -0.4% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00329 | -35.0% | -0.1153% | -0.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00175 | 65.8% | 0.1150% | 0.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00295 | -38.6% | 0.1138% | 0.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00337 | 33.8% | -0.1138% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.14 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **20,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
