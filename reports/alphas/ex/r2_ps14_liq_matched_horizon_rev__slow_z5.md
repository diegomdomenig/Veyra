# r2_ps14_liq_matched_horizon_rev__slow_z5

-Z_5 to t-1 only in the slowest third (plateau).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.55 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 8.8% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.81 |
| residual Sharpe after momentum and reversal | 0.70 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.81 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 0.67 | 0.75 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.03 |
| Sharpe, gross, best-net half-life | 0.59 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.58 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.70** | 0.01 | 0.51 | 0.69 |
| unsmoothed (h0) | 1.05 | 0.70 | 0.01 | 0.51 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.12 | -0.15 | 0.11 | 0.12 | -0.58 | -0.33 | -0.24 | -0.25 | 0.29 | 0.34 | 0.27 | 0.27 | -0.18 | 0.58 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 1.05 | -5.84% | 7.99% | 63.4% |
| 2 | -1.14 | 0.85 | -2.60% | 4.30% | 34.1% |
| 5 | -0.63 | 0.80 | -1.43% | 2.99% | 23.7% |
| 10 | -0.25 | 0.83 | -0.57% | 2.18% | 17.3% |
| 20 | -0.04 | 0.76 | -0.08% | 1.55% | 12.3% |
| 40 | 0.01 | 0.59 | 0.02% | 1.10% | 8.8% |
| 60 | -0.02 | 0.47 | -0.05% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.01 | -0.04 | -0.02 | -0.02 | -0.01 | -0.01 | -0.00 | 0.03 | 0.02 | -0.02 | 0.01 | 0.02 | -0.01 | 0.01 | -0.04 | -0.05 | -0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.61 | -3.89 | 2.61 | -3.89 | 2.15 | 1.25 |
| 2013 | 0.25 | 3.27 | -4.33 | 3.27 | -4.33 | 1.49 | 0.47 |
| 2014 | 0.07 | 0.35 | -5.18 | 0.35 | -5.18 | 0.99 | 0.00 |
| 2015 | -0.10 | 1.47 | -4.56 | 1.47 | -4.56 | -1.05 | -1.72 |
| 2016 | -0.15 | -0.09 | -5.12 | -0.09 | -5.12 | 1.78 | 0.84 |
| 2017 | 0.09 | 1.01 | -5.22 | 1.01 | -5.22 | 0.38 | -0.46 |
| 2018 | 0.10 | 0.91 | -4.11 | 0.91 | -4.11 | -0.44 | -1.13 |
| 2019 | -0.02 | 0.21 | -5.17 | 0.21 | -5.17 | 1.65 | 0.96 |
| 2020 | 0.08 | 1.90 | 0.37 | 1.90 | 0.37 | 0.22 | -0.05 |
| 2021 | -0.13 | 0.48 | -3.12 | 0.48 | -3.12 | 0.98 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.41% against 2.40%).
- Against the market: long side 1.38% a year (Sharpe 0.48), short side 1.03% (Sharpe 0.29; positive = its names lagged the market); long share 57%. Raw: long 9.26%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.82% | 0.66 | 0.41 |
| mid | 26% | 0.63% | 0.60 | 0.28 |
| high | 40% | 0.95% | 0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASBC@2004-01-02 | ASB | 0.054% | 2.2% | 2285 |
| CVI@2007-10-23 | CVI | -0.050% | -2.1% | 835 |
| GBCI@2004-01-02 | GBCI | -0.047% | -2.0% | 2517 |
| CEY@2004-01-02 | FIS | 0.046% | 1.9% | 2002 |
| BPFH@2004-01-02 |  | 0.043% | 1.8% | 1822 |
| FULT@2004-01-02 | FULT | 0.042% | 1.8% | 2454 |
| SC@2014-01-23 | SC | 0.041% | 1.7% | 1046 |
| CME@2004-01-02 | CME | -0.039% | -1.6% | 2185 |
| UNP@2004-01-02 | UNP | 0.036% | 1.5% | 2464 |
| ERIE@2004-01-02 | ERIE | -0.036% | -1.5% | 2392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00334 | 71.5% | 0.2388% | 1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00240 | 92.6% | -0.2226% | -0.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00277 | 62.9% | -0.1741% | -0.7% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00375 | -38.6% | 0.1450% | 0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00305 | 47.2% | -0.1441% | -0.6% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00421 | -32.9% | 0.1385% | 0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00357 | 33.8% | -0.1208% | -0.5% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00165 | 69.6% | 0.1149% | 0.5% |  |
| 2020-03-24 | SC@2014-01-23 | SC | 0.00410 | 27.6% | 0.1132% | 0.5% |  |
| 2019-03-08 | DXPE@2004-01-02 | DXPE | 0.00333 | 33.0% | 0.1100% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **10,866**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
