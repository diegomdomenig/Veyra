# r2_ps18_lowvol_move_rev__slow_mirror_steep

Steeper mirror clip(1 + 2 av, 0, 3), slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.54** |
| Sharpe, gross, unsmoothed | 1.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.40 / 1.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.53 / 1.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.52 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 11.3% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.54 | 1.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.54 | 1.30 |
| residual Sharpe after momentum and reversal | 1.40 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.30 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 2.88 | 2.76 |
| P&L t-stat, gross, unsmoothed | 4.17 | 3.63 |
| Sharpe, gross, best-net half-life | 0.58 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.00 |
| best-net half-life | 40 | 60 |
| style R² | 0.57 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.54 | **1.40** | 0.00 | 0.38 | 0.53 |
| unsmoothed (h0) | 1.54 | 1.40 | 0.00 | 0.38 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | -0.13 | -0.12 | 0.09 | 0.13 | -0.57 | -0.36 | -0.22 | -0.24 | 0.28 | 0.34 | 0.26 | 0.26 | -0.17 | 0.57 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | 1.54 | -6.91% | 9.68% | 76.8% |
| 2 | -1.59 | 1.30 | -3.29% | 5.74% | 45.5% |
| 5 | -0.91 | 1.11 | -1.90% | 3.95% | 31.3% |
| 10 | -0.51 | 1.00 | -1.05% | 2.85% | 22.6% |
| 20 | -0.28 | 0.82 | -0.58% | 2.02% | 16.0% |
| 40 | -0.21 | 0.58 | -0.45% | 1.43% | 11.3% |
| 60 | -0.22 | 0.43 | -0.49% | 1.18% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.06 | -0.01 | -0.06 | 0.02 | 0.06 | -0.05 | -0.05 | -0.03 | 0.03 | 0.03 | 0.02 | 0.00 | 0.05 | 0.01 | 0.09 | -0.00 | 0.01 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 3.19 | -5.65 | 3.19 | -5.65 | 2.05 | 0.87 |
| 2013 | 0.22 | 3.61 | -6.53 | 3.61 | -6.53 | 1.35 | -0.03 |
| 2014 | 0.30 | 1.46 | -6.11 | 1.46 | -6.11 | 0.58 | -0.71 |
| 2015 | 0.07 | 1.48 | -6.81 | 1.48 | -6.81 | -1.07 | -1.96 |
| 2016 | -0.04 | 0.20 | -6.35 | 0.20 | -6.35 | 1.02 | -0.20 |
| 2017 | 0.23 | 1.91 | -6.98 | 1.91 | -6.98 | 0.06 | -1.10 |
| 2018 | 0.22 | 1.51 | -5.44 | 1.51 | -5.44 | -0.45 | -1.40 |
| 2019 | 0.07 | 1.97 | -6.34 | 1.97 | -6.34 | 2.19 | 1.21 |
| 2020 | 0.29 | 2.30 | 0.14 | 2.30 | 0.14 | 0.49 | 0.13 |
| 2021 | 0.02 | 0.87 | -4.23 | 0.87 | -4.23 | 1.04 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.54

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 3.01% against 3.02%).
- Against the market: long side 1.69% a year (Sharpe 0.58), short side 1.34% (Sharpe 0.38; positive = its names lagged the market); long share 56%. Raw: long 9.57%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.41% | 1.30 | 0.41 |
| mid | 27% | 0.82% | 0.86 | 0.28 |
| high | 26% | 0.78% | 0.87 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.047% | 1.6% | 2206 |
| SBCF@2004-01-02 | SBCF | 0.045% | 1.5% | 1078 |
| USM@2004-01-02 | USM | 0.042% | 1.4% | 1833 |
| TCB@2004-01-02 |  | 0.042% | 1.4% | 1521 |
| SYKE@2004-01-02 | SYKE | 0.041% | 1.4% | 1763 |
| COKE@2004-01-02 | COKE | -0.041% | -1.4% | 1339 |
| FULT@2004-01-02 | FULT | 0.040% | 1.3% | 2454 |
| CVI@2007-10-23 | CVI | -0.039% | -1.3% | 835 |
| SLAB@2004-01-02 | SLAB | 0.037% | 1.2% | 999 |
| CME@2004-01-02 | CME | -0.036% | -1.2% | 2185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00324 | 92.6% | 0.2996% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00305 | 62.9% | -0.1921% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00337 | 47.2% | -0.1590% | -0.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00221 | 71.5% | 0.1581% | 0.5% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00364 | -32.9% | 0.1197% | 0.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00179 | 65.8% | 0.1181% | 0.4% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00279 | 42.1% | -0.1176% | -0.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00326 | 36.0% | -0.1172% | -0.4% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.00331 | -35.0% | -0.1161% | -0.4% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.00407 | -27.8% | -0.1131% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.16 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **20,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
