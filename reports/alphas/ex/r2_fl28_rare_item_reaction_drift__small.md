# r2_fl28_rare_item_reaction_drift__small

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+10; the less liquid half only (63-session dollar-volume rank through t-1; names outside neutral).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.46 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 20% / 1% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.27 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.23 | 0.15 |
| residual Sharpe after momentum and reversal | 0.40 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.38 |
| rank IC x 100 | 0.20 | 0.17 |
| IC t-stat | 2.42 | 2.04 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.47 |
| Sharpe, gross, best-net half-life | -0.07 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.72 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.40** | 0.01 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.23 | 0.27 | 0.02 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.01 | -0.02 | -0.01 | -0.08 | 0.06 | 0.03 | 0.01 | -0.01 | -0.03 | -0.05 | -0.00 | -0.05 | 0.01 | 0.02 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.23 | -3.38% | 3.60% | 28.6% |
| 2 | -1.08 | 0.35 | -2.13% | 2.56% | 20.3% |
| 5 | -0.95 | 0.26 | -1.74% | 1.96% | 15.6% |
| 10 | -0.82 | 0.16 | -1.41% | 1.44% | 11.4% |
| 20 | -0.70 | 0.08 | -1.14% | 1.02% | 8.1% |
| 40 | -0.68 | -0.07 | -1.11% | 0.75% | 6.0% |
| 60 | -0.72 | -0.17 | -1.18% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.09 | 0.11 | 0.03 | 0.03 | 0.02 | 0.08 | 0.07 | 0.03 | 0.07 | 0.03 | 0.05 | 0.06 | 0.05 | 0.01 | 0.06 | 0.07 | 0.10 | 0.19 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.81 | -2.47 | -0.76 | -2.87 | -1.64 | -2.40 |
| 2013 | 0.08 | 0.80 | -0.93 | 1.28 | -0.90 | 0.73 | 0.02 |
| 2014 | 0.49 | 2.00 | 0.16 | 1.53 | -0.87 | 1.05 | 0.35 |
| 2015 | 0.03 | -0.56 | -2.04 | -0.51 | -2.39 | 0.12 | -0.48 |
| 2016 | 0.39 | 0.45 | -0.95 | 0.23 | -1.56 | -0.23 | -0.90 |
| 2017 | 0.05 | 0.15 | -1.26 | 0.13 | -1.70 | -0.12 | -0.80 |
| 2018 | 0.16 | 1.86 | 0.50 | 1.13 | -0.61 | 0.71 | 0.09 |
| 2019 | -0.10 | 0.73 | -0.70 | 0.81 | -0.99 | -1.04 | -1.65 |
| 2020 | 0.38 | -0.43 | -1.44 | -0.54 | -1.87 | -0.38 | -0.83 |
| 2021 | 0.13 | -0.21 | -1.69 | -0.45 | -2.38 | 0.27 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: 94% of the gross P&L (20% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.87% against 0.68%).
- Against the market: long side 0.12% a year (Sharpe 0.05), short side 0.55% (Sharpe 0.23; positive = its names lagged the market); long share 18%. Raw: long 8.00%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.13% | -0.08 | 0.65 |
| mid | 119% | 0.81% | 0.65 | 0.35 |
| high | 0% | 0.00% | 0.09 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.115% | 16.8% | 1340 |
| LXU@2004-01-02 | LXU | -0.108% | -15.8% | 1592 |
| PATK@2004-01-02 | PATK | -0.075% | -10.9% | 1490 |
| CHGO@2004-01-02 | BJRI | -0.073% | -10.7% | 2517 |
| FOLD@2007-05-31 | FOLD | 0.071% | 10.3% | 1781 |
| EVH@2015-06-05 | EVH | -0.071% | -10.3% | 1299 |
| LCI@2004-01-02 | LCI | 0.070% | 10.3% | 1548 |
| CADE@2017-04-13 | CADE | 0.070% | 10.2% | 773 |
| MNTA@2004-06-22 |  | 0.068% | 9.9% | 2224 |
| ZYNE@2015-08-05 | ZYNE | -0.064% | -9.3% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00267 | 230.9% | 0.6168% | 9.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00441 | 130.4% | -0.5756% | -8.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00316 | 172.2% | -0.5450% | -8.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00454 | 103.9% | -0.4715% | -6.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00436 | 96.0% | -0.4180% | -6.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00461 | 87.7% | -0.4040% | -5.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00472 | -85.4% | -0.4026% | -5.9% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00558 | -69.4% | -0.3873% | -5.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00408 | 92.6% | -0.3776% | -5.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00455 | -81.2% | 0.3692% | 5.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 38% of the gross P&L (19% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.66% against 0.48%).
- Against the market: long side 0.10% a year (Sharpe 0.04), short side 0.37% (Sharpe 0.15; positive = its names lagged the market); long share 21%. Raw: long 7.97%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.12% | -0.07 | 0.65 |
| mid | 126% | 0.60% | 0.45 | 0.35 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | 0.117% | 24.6% | 1187 |
| PATK@2004-01-02 | PATK | -0.090% | -18.9% | 1490 |
| LXU@2004-01-02 | LXU | -0.089% | -18.6% | 1592 |
| CZR@2012-02-08 | CZR | -0.084% | -17.7% | 1039 |
| IHP@2004-01-02 | DIN | 0.084% | 17.6% | 2258 |
| MNTA@2004-06-22 | MNTA | 0.083% | 17.4% | 2093 |
| ZGNX@2010-11-23 | ZGNX | -0.070% | -14.7% | 1315 |
| CHGO@2004-01-02 | BJRI | -0.070% | -14.7% | 2489 |
| CADE@2017-04-13 | CADE | 0.070% | 14.6% | 529 |
| IPXL@2004-01-02 |  | 0.070% | 14.6% | 1283 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00410 | 172.2% | -0.7057% | -14.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00295 | 230.9% | 0.6801% | 14.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00435 | 130.4% | -0.5676% | -11.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00428 | 103.9% | -0.4449% | -9.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00401 | 96.0% | -0.3848% | -8.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00441 | -81.2% | 0.3583% | 7.5% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00408 | 87.7% | -0.3578% | -7.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00516 | -69.4% | -0.3578% | -7.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00393 | -85.4% | -0.3352% | -7.0% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00348 | 86.9% | 0.3022% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.22 | -1.93 |

## Trials

Trials in this window, every evaluation counted: **22,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
