# r2_fq49_owner_earnings_yield__xval

Rank of the main score less its fit on the ranks of EBIT / EV, E/P and book-to-price within industry: owner earnings beyond the plain value yields.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 10% / 0% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 2.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / 0.94% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.76 |
| residual Sharpe after momentum and reversal | 1.07 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.80 |
| rank IC x 100 | 0.73 | 1.26 |
| IC t-stat | 2.84 | 3.03 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.20 |
| Sharpe, gross, best-net half-life | 1.09 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.61 |
| best-net half-life | 0 | 2 |
| style R² | 0.62 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.07** | 0.16 | -0.01 | 0.11 |
| unsmoothed (h0) | 1.09 | 1.07 | 0.16 | -0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.35 | -0.35 | -0.06 | -0.11 | -0.24 | 0.33 | 0.04 | -0.11 | 0.27 | 0.25 | 0.38 | 0.68 | 0.39 | -0.12 | 0.62 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 1.09 | 1.85% | 0.54% | 4.3% |
| 2 | 0.76 | 1.02 | 1.85% | 0.39% | 3.1% |
| 5 | 0.74 | 0.99 | 1.82% | 0.35% | 2.8% |
| 10 | 0.70 | 0.94 | 1.73% | 0.34% | 2.7% |
| 20 | 0.69 | 0.92 | 1.71% | 0.32% | 2.6% |
| 40 | 0.69 | 0.91 | 1.76% | 0.31% | 2.5% |
| 60 | 0.67 | 0.89 | 1.75% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.67 | 0.63 | 0.63 | 0.62 | 0.61 | 0.62 | 0.60 | 0.56 | 0.55 | 0.55 | 0.54 | 0.56 | 0.54 | 0.53 | 0.51 | 0.47 | 0.44 | 0.48 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.13 | 1.80 | 1.52 | 1.80 | 1.52 | 1.80 | 1.52 |
| 2023 | 0.32 | 0.06 | -0.33 | 0.06 | -0.33 | 0.06 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 12% of the gross P&L (10% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.66% against 2.63%).
- Against the market: long side 1.71% a year (Sharpe 1.08), short side 0.94% (Sharpe 0.62; positive = its names lagged the market); long share 65%. Raw: long 2.63%, short 0.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.51% | 1.26 | 0.37 |
| mid | 7% | 0.18% | 0.18 | 0.32 |
| high | 36% | 0.94% | 1.00 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.131% | -5.0% | 478 |
| EVA@2015-04-29 | EVA | 0.110% | 4.2% | 378 |
| MAXR@2017-10-10 |  | 0.110% | 4.2% | 336 |
| GPS@2004-01-02 | GPS | 0.104% | 3.9% | 501 |
| EGRX@2014-02-12 | EGRX | 0.100% | 3.8% | 501 |
| ALEC@2019-02-07 | ALEC | -0.097% | -3.7% | 501 |
| SNTA@2007-02-06 | MDGL | -0.097% | -3.7% | 501 |
| NVAX@2004-01-02 | NVAX | -0.095% | -3.6% | 500 |
| SHC@2020-11-20 | SHC | -0.094% | -3.6% | 312 |
| ULCC@2021-04-01 | ULCC | 0.092% | 3.5% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00183 | 124.8% | 0.2288% | 4.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00073 | 268.1% | -0.1961% | -3.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00056 | 259.7% | -0.1456% | -2.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00206 | 65.6% | 0.1350% | 2.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00188 | 67.7% | 0.1276% | 2.4% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00113 | 99.7% | -0.1128% | -2.2% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00196 | 52.6% | 0.1031% | 2.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00067 | 135.8% | -0.0916% | -1.7% |  |
| 2022-11-10 | TBRG@2018-07-17 | RPAY | 0.00174 | 50.7% | 0.0883% | 1.7% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | 0.00208 | 41.6% | 0.0866% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.65 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **4,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
