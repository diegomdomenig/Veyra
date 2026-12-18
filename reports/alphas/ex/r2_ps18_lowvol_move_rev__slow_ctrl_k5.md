# r2_ps18_lowvol_move_rev__slow_ctrl_k5

Plain, k = 5, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.55 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.81 |
| residual Sharpe after momentum and reversal | 0.71 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.82 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 0.66 | 0.77 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.04 |
| Sharpe, gross, best-net half-life | 0.59 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.16 |
| best-net half-life | 40 | 40 |
| style R² | 0.58 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.71** | 0.01 | 0.51 | 0.69 |
| unsmoothed (h0) | 1.05 | 0.71 | 0.01 | 0.51 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.12 | -0.15 | 0.11 | 0.12 | -0.58 | -0.33 | -0.24 | -0.25 | 0.29 | 0.34 | 0.27 | 0.27 | -0.18 | 0.58 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 1.05 | -5.82% | 7.98% | 63.3% |
| 2 | -1.16 | 0.84 | -2.63% | 4.29% | 34.1% |
| 5 | -0.65 | 0.78 | -1.47% | 2.99% | 23.7% |
| 10 | -0.27 | 0.81 | -0.61% | 2.18% | 17.3% |
| 20 | -0.05 | 0.75 | -0.11% | 1.55% | 12.3% |
| 40 | 0.00 | 0.59 | 0.00% | 1.10% | 8.8% |
| 60 | -0.02 | 0.47 | -0.06% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.02 | -0.04 | -0.02 | -0.02 | -0.02 | 0.00 | -0.00 | 0.03 | 0.02 | -0.03 | 0.01 | 0.02 | -0.00 | 0.01 | -0.05 | -0.05 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.63 | -3.88 | 2.63 | -3.88 | 2.16 | 1.26 |
| 2013 | 0.27 | 3.26 | -4.32 | 3.26 | -4.32 | 1.50 | 0.48 |
| 2014 | 0.06 | 0.36 | -5.17 | 0.36 | -5.17 | 1.00 | 0.01 |
| 2015 | -0.10 | 1.49 | -4.51 | 1.49 | -4.51 | -1.05 | -1.72 |
| 2016 | -0.19 | -0.08 | -5.11 | -0.08 | -5.11 | 1.76 | 0.82 |
| 2017 | 0.09 | 0.98 | -5.20 | 0.98 | -5.20 | 0.39 | -0.46 |
| 2018 | 0.11 | 0.92 | -4.08 | 0.92 | -4.08 | -0.45 | -1.14 |
| 2019 | -0.02 | 0.23 | -5.12 | 0.23 | -5.12 | 1.68 | 0.99 |
| 2020 | 0.09 | 1.90 | 0.36 | 1.90 | 0.36 | 0.19 | -0.09 |
| 2021 | -0.11 | 0.49 | -3.11 | 0.49 | -3.11 | 0.96 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.42% against 2.41%).
- Against the market: long side 1.39% a year (Sharpe 0.48), short side 1.02% (Sharpe 0.29; positive = its names lagged the market); long share 58%. Raw: long 9.27%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.83% | 0.66 | 0.41 |
| mid | 26% | 0.63% | 0.60 | 0.28 |
| high | 40% | 0.95% | 0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASBC@2004-01-02 | ASB | 0.054% | 2.3% | 2285 |
| CVI@2007-10-23 | CVI | -0.049% | -2.1% | 835 |
| GBCI@2004-01-02 | GBCI | -0.048% | -2.0% | 2517 |
| CEY@2004-01-02 | FIS | 0.047% | 1.9% | 2002 |
| SC@2014-01-23 | SC | 0.043% | 1.8% | 1046 |
| FULT@2004-01-02 | FULT | 0.043% | 1.8% | 2454 |
| BPFH@2004-01-02 |  | 0.040% | 1.7% | 1822 |
| CME@2004-01-02 | CME | -0.037% | -1.5% | 2185 |
| ERIE@2004-01-02 | ERIE | -0.037% | -1.5% | 2392 |
| PPC@2009-12-29 | PPC | -0.036% | -1.5% | 824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00333 | 71.5% | 0.2378% | 1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00247 | 92.6% | -0.2283% | -0.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00285 | 62.9% | -0.1791% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00304 | 47.2% | -0.1434% | -0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00355 | -38.6% | 0.1373% | 0.6% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00417 | -32.9% | 0.1371% | 0.6% |  |
| 2020-03-24 | SC@2014-01-23 | SC | 0.00444 | 27.6% | 0.1225% | 0.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00359 | 33.8% | -0.1214% | -0.5% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00166 | 69.6% | 0.1155% | 0.5% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00336 | 33.0% | 0.1111% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.05 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **20,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
