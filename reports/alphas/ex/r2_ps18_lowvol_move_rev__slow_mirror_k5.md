# r2_ps18_lowvol_move_rev__slow_mirror_k5

Mirror, k = 5, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.50 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.16% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.90 |
| residual Sharpe after momentum and reversal | 0.88 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.91 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.36 | 0.99 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.21 |
| Sharpe, gross, best-net half-life | 0.52 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.57 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **0.88** | 0.00 | 0.48 | 0.67 |
| unsmoothed (h0) | 1.15 | 0.88 | 0.00 | 0.48 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.25 | -0.13 | -0.14 | 0.10 | 0.13 | -0.58 | -0.32 | -0.23 | -0.25 | 0.29 | 0.34 | 0.27 | 0.27 | -0.18 | 0.57 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.50 | 1.15 | -5.44% | 7.70% | 61.1% |
| 2 | -1.18 | 0.92 | -2.56% | 4.28% | 34.0% |
| 5 | -0.70 | 0.83 | -1.48% | 3.01% | 23.9% |
| 10 | -0.34 | 0.82 | -0.73% | 2.21% | 17.5% |
| 20 | -0.14 | 0.72 | -0.30% | 1.58% | 12.5% |
| 40 | -0.11 | 0.52 | -0.23% | 1.13% | 8.9% |
| 60 | -0.13 | 0.39 | -0.31% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.02 | -0.04 | -0.01 | -0.01 | -0.02 | -0.01 | 0.00 | 0.03 | 0.03 | 0.02 | 0.03 | 0.04 | -0.00 | 0.02 | -0.02 | -0.03 | -0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.75 | -3.73 | 2.75 | -3.73 | 2.05 | 1.11 |
| 2013 | 0.25 | 3.19 | -4.49 | 3.19 | -4.49 | 1.22 | 0.14 |
| 2014 | 0.11 | 0.66 | -5.08 | 0.66 | -5.08 | 0.59 | -0.44 |
| 2015 | -0.01 | 1.43 | -4.68 | 1.43 | -4.68 | -1.18 | -1.88 |
| 2016 | -0.12 | -0.10 | -5.13 | -0.10 | -5.13 | 1.19 | 0.19 |
| 2017 | 0.15 | 1.15 | -5.13 | 1.15 | -5.13 | 0.23 | -0.68 |
| 2018 | 0.14 | 0.99 | -4.05 | 0.99 | -4.05 | -0.50 | -1.25 |
| 2019 | 0.00 | 0.77 | -4.79 | 0.77 | -4.79 | 1.93 | 1.18 |
| 2020 | 0.17 | 2.01 | 0.45 | 2.01 | 0.45 | 0.28 | -0.01 |
| 2021 | -0.11 | 0.50 | -3.24 | 0.50 | -3.24 | 1.00 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.52% against 2.50%).
- Against the market: long side 1.44% a year (Sharpe 0.50), short side 1.07% (Sharpe 0.30; positive = its names lagged the market); long share 57%. Raw: long 9.32%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.93% | 0.81 | 0.41 |
| mid | 27% | 0.66% | 0.67 | 0.28 |
| high | 36% | 0.90% | 0.93 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASBC@2004-01-02 | ASB | 0.051% | 2.0% | 2285 |
| GBCI@2004-01-02 | GBCI | -0.049% | -2.0% | 2517 |
| CVI@2007-10-23 | CVI | -0.043% | -1.7% | 835 |
| SC@2014-01-23 | SC | 0.042% | 1.7% | 1046 |
| FULT@2004-01-02 | FULT | 0.040% | 1.6% | 2454 |
| CEY@2004-01-02 | FIS | 0.039% | 1.6% | 2002 |
| MA@2006-05-25 | MA | 0.036% | 1.5% | 2323 |
| USM@2004-01-02 | USM | 0.036% | 1.5% | 1833 |
| ERIE@2004-01-02 | ERIE | -0.036% | -1.4% | 2392 |
| CME@2004-01-02 | CME | -0.036% | -1.4% | 2185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00283 | 71.5% | 0.2024% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00214 | 92.6% | -0.1977% | -0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00286 | 62.9% | -0.1802% | -0.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00303 | 47.2% | -0.1432% | -0.6% |  |
| 2021-03-15 | SJR@2004-01-02 | SJR | -0.00333 | 41.4% | -0.1380% | -0.6% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00414 | -32.9% | 0.1362% | 0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00334 | -38.6% | 0.1289% | 0.5% |  |
| 2020-03-24 | SC@2014-01-23 | SC | 0.00402 | 27.6% | 0.1109% | 0.4% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00335 | -32.8% | 0.1100% | 0.4% |  |
| 2020-03-13 | KLIC@2004-01-02 | KLIC | -0.00452 | 24.1% | -0.1088% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **19,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
