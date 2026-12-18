# r2_ps18_lowvol_move_rev__slow_ctrl

PS18 plain, k = 3, only in PS14's slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.49 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.45 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 11.0% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.36% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.31 | 1.10 |
| residual Sharpe after momentum and reversal | 1.08 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.09 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 1.64 | 1.90 |
| P&L t-stat, gross, unsmoothed | 3.49 | 3.03 |
| Sharpe, gross, best-net half-life | 0.66 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.31 | **1.08** | 0.00 | 0.44 | 0.56 |
| unsmoothed (h0) | 1.31 | 1.08 | 0.00 | 0.44 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.12 | -0.15 | 0.11 | 0.12 | -0.57 | -0.38 | -0.23 | -0.24 | 0.28 | 0.34 | 0.27 | 0.26 | -0.17 | 0.58 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.45 | 1.31 | -7.54% | 10.15% | 80.6% |
| 2 | -1.49 | 1.13 | -3.41% | 5.75% | 45.6% |
| 5 | -0.82 | 0.98 | -1.89% | 3.91% | 31.1% |
| 10 | -0.37 | 0.95 | -0.87% | 2.81% | 22.3% |
| 20 | -0.11 | 0.85 | -0.26% | 1.98% | 15.7% |
| 40 | -0.04 | 0.66 | -0.09% | 1.39% | 11.0% |
| 60 | -0.05 | 0.53 | -0.13% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | -0.01 | -0.05 | -0.01 | 0.03 | -0.04 | -0.06 | -0.03 | 0.05 | 0.08 | 0.03 | -0.07 | -0.01 | 0.03 | 0.08 | -0.00 | 0.01 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 3.08 | -5.43 | 3.08 | -5.43 | 2.28 | 1.19 |
| 2013 | 0.18 | 3.80 | -6.54 | 3.80 | -6.54 | 1.79 | 0.55 |
| 2014 | 0.24 | 1.03 | -6.25 | 1.03 | -6.25 | 1.20 | 0.02 |
| 2015 | 0.04 | 1.76 | -6.27 | 1.76 | -6.27 | -0.88 | -1.68 |
| 2016 | -0.07 | 0.23 | -6.09 | 0.23 | -6.09 | 1.72 | 0.63 |
| 2017 | 0.13 | 0.98 | -7.47 | 0.98 | -7.47 | 0.28 | -0.74 |
| 2018 | 0.16 | 0.98 | -5.51 | 0.98 | -5.51 | -0.39 | -1.21 |
| 2019 | 0.01 | 1.20 | -6.46 | 1.20 | -6.46 | 1.84 | 0.99 |
| 2020 | 0.25 | 2.24 | 0.21 | 2.24 | 0.21 | 0.29 | -0.03 |
| 2021 | -0.13 | 0.33 | -4.21 | 0.33 | -4.21 | 0.94 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.31

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.84% against 2.86%).
- Against the market: long side 1.64% a year (Sharpe 0.56), short side 1.24% (Sharpe 0.35; positive = its names lagged the market); long share 57%. Raw: long 9.51%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.31% | 1.05 | 0.41 |
| mid | 24% | 0.69% | 0.65 | 0.28 |
| high | 30% | 0.87% | 0.90 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.049% | 1.7% | 2206 |
| CVI@2007-10-23 | CVI | -0.047% | -1.7% | 835 |
| SBCF@2004-01-02 | SBCF | 0.045% | 1.6% | 1078 |
| ITT@2004-01-02 | ITT | 0.044% | 1.5% | 1363 |
| COKE@2004-01-02 | COKE | -0.043% | -1.5% | 1339 |
| USM@2004-01-02 | USM | 0.043% | 1.5% | 1833 |
| SLAB@2004-01-02 | SLAB | 0.042% | 1.5% | 999 |
| FULT@2004-01-02 | FULT | 0.041% | 1.4% | 2454 |
| CME@2004-01-02 | CME | -0.037% | -1.3% | 2185 |
| TDS@2004-01-02 | TDS | 0.037% | 1.3% | 730 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00282 | 92.6% | 0.2612% | 0.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00278 | 71.5% | 0.1986% | 0.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00303 | 62.9% | -0.1904% | -0.7% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00254 | 65.8% | 0.1674% | 0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00477 | 33.8% | -0.1613% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00309 | 47.2% | -0.1461% | -0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00309 | 42.1% | -0.1298% | -0.5% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00318 | 36.0% | -0.1144% | -0.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00289 | -38.6% | 0.1115% | 0.4% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | 0.00331 | -33.5% | -0.1111% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **19,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
