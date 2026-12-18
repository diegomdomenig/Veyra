# r2_ps18_lowvol_move_rev__slow_mirror_perp

Mirror with the av net of the move size weight, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.36 / 1.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.43 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 11.2% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.26 |
| residual Sharpe after momentum and reversal | 1.36 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.25 |
| rank IC x 100 | 0.16 | 0.24 |
| IC t-stat | 2.48 | 2.83 |
| P&L t-stat, gross, unsmoothed | 4.07 | 3.51 |
| Sharpe, gross, best-net half-life | 0.64 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.57 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.36** | 0.00 | 0.41 | 0.54 |
| unsmoothed (h0) | 1.51 | 1.36 | 0.00 | 0.41 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | -0.12 | -0.13 | 0.09 | 0.13 | -0.57 | -0.37 | -0.22 | -0.24 | 0.28 | 0.34 | 0.26 | 0.26 | -0.17 | 0.57 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.43 | 1.51 | -7.10% | 9.97% | 79.1% |
| 2 | -1.52 | 1.24 | -3.29% | 5.71% | 45.4% |
| 5 | -0.85 | 1.06 | -1.85% | 3.92% | 31.1% |
| 10 | -0.44 | 1.00 | -0.94% | 2.83% | 22.4% |
| 20 | -0.19 | 0.86 | -0.41% | 2.00% | 15.9% |
| 40 | -0.12 | 0.64 | -0.26% | 1.41% | 11.2% |
| 60 | -0.14 | 0.49 | -0.31% | 1.17% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.05 | -0.03 | -0.05 | 0.00 | 0.03 | -0.05 | -0.06 | -0.02 | 0.04 | 0.05 | 0.02 | -0.02 | 0.04 | 0.02 | 0.09 | -0.00 | 0.02 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 3.22 | -5.60 | 3.22 | -5.60 | 2.28 | 1.11 |
| 2013 | 0.24 | 3.83 | -6.24 | 3.83 | -6.24 | 1.67 | 0.34 |
| 2014 | 0.17 | 1.51 | -5.96 | 1.51 | -5.96 | 0.90 | -0.33 |
| 2015 | 0.06 | 1.73 | -6.60 | 1.73 | -6.60 | -0.99 | -1.84 |
| 2016 | -0.07 | 0.23 | -6.26 | 0.23 | -6.26 | 1.21 | 0.04 |
| 2017 | 0.17 | 1.41 | -7.34 | 1.41 | -7.34 | 0.08 | -1.02 |
| 2018 | 0.18 | 1.15 | -5.63 | 1.15 | -5.63 | -0.39 | -1.30 |
| 2019 | 0.08 | 2.05 | -6.21 | 2.05 | -6.21 | 2.10 | 1.16 |
| 2020 | 0.25 | 2.36 | 0.26 | 2.36 | 0.26 | 0.41 | 0.07 |
| 2021 | 0.07 | 0.66 | -4.23 | 0.66 | -4.23 | 1.10 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 3.10% against 3.12%).
- Against the market: long side 1.73% a year (Sharpe 0.59), short side 1.40% (Sharpe 0.40; positive = its names lagged the market); long share 55%. Raw: long 9.60%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.45% | 1.26 | 0.41 |
| mid | 25% | 0.78% | 0.78 | 0.28 |
| high | 29% | 0.89% | 0.95 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.050% | 1.6% | 2206 |
| USM@2004-01-02 | USM | 0.047% | 1.5% | 1833 |
| SBCF@2004-01-02 | SBCF | 0.044% | 1.4% | 1078 |
| SYKE@2004-01-02 | SYKE | 0.043% | 1.4% | 1763 |
| COKE@2004-01-02 | COKE | -0.042% | -1.3% | 1339 |
| SLAB@2004-01-02 | SLAB | 0.041% | 1.3% | 999 |
| FULT@2004-01-02 | FULT | 0.040% | 1.3% | 2454 |
| CVI@2007-10-23 | CVI | -0.040% | -1.3% | 835 |
| TCB@2004-01-02 |  | 0.039% | 1.3% | 1521 |
| SC@2014-01-23 | SC | 0.037% | 1.2% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00322 | 92.6% | 0.2984% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00302 | 62.9% | -0.1898% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00251 | 71.5% | 0.1793% | 0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00335 | 47.2% | -0.1580% | -0.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00226 | 65.8% | 0.1484% | 0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00361 | 33.8% | -0.1221% | -0.4% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00365 | -32.9% | 0.1199% | 0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00331 | 36.0% | -0.1190% | -0.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00298 | -38.6% | 0.1151% | 0.4% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.00405 | -27.8% | -0.1125% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.15 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **20,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
