# r2_fl28_rare_item_reaction_drift__ssum_h5

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's summed item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+5.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.55 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 21% / 42% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.46 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.67 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.49 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.56 | 0.48 |
| residual Sharpe after momentum and reversal | 0.65 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.46 |
| rank IC x 100 | 0.14 | 0.07 |
| IC t-stat | 1.23 | 0.66 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.57 |
| Sharpe, gross, best-net half-life | 0.16 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.73 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.58 | **0.65** | 0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.65 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | 0.02 | -0.01 | -0.02 | -0.04 | 0.04 | -0.02 | 0.02 | 0.00 | -0.02 | 0.00 | -0.01 | 0.00 | 0.04 | 0.01 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.18 | 0.56 | -5.33% | 6.02% | 47.7% |
| 2 | -2.46 | 0.58 | -3.54% | 4.12% | 32.7% |
| 5 | -1.91 | 0.44 | -2.41% | 2.71% | 21.5% |
| 10 | -1.42 | 0.37 | -1.63% | 1.80% | 14.3% |
| 20 | -1.01 | 0.32 | -1.10% | 1.21% | 9.6% |
| 40 | -0.77 | 0.22 | -0.86% | 0.86% | 6.8% |
| 60 | -0.69 | 0.16 | -0.79% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.01 | 0.11 | -0.05 | -0.02 | 0.02 | -0.10 | 0.01 | 0.11 | 0.08 | -0.03 | -0.04 | -0.13 | -0.15 | -0.08 | -0.09 | -0.07 | 0.03 | 0.07 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -0.34 | -3.78 | -0.40 | -4.82 | -1.43 | -2.46 |
| 2013 | 0.13 | -0.14 | -3.72 | 0.07 | -4.49 | -0.24 | -1.23 |
| 2014 | 0.38 | 1.46 | -2.35 | 1.03 | -3.72 | 1.35 | 0.45 |
| 2015 | -0.45 | -1.81 | -5.11 | -0.83 | -5.02 | 0.17 | -0.74 |
| 2016 | 0.43 | 1.98 | -1.25 | 2.04 | -1.88 | 0.04 | -0.81 |
| 2017 | 0.27 | -0.03 | -3.74 | -0.82 | -5.30 | 0.62 | -0.41 |
| 2018 | -0.37 | 2.09 | -0.79 | 1.17 | -2.53 | 0.31 | -0.55 |
| 2019 | 0.32 | -0.85 | -4.10 | -0.14 | -4.27 | -1.90 | -2.79 |
| 2020 | 0.45 | 1.47 | -0.66 | 1.31 | -1.21 | 1.18 | 0.54 |
| 2021 | 0.40 | 1.15 | -1.44 | 1.23 | -1.82 | 0.75 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.58

- Top 1% of name-days: 139% of the gross P&L (21% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.76% against 0.83%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.77% (Sharpe 0.61; positive = its names lagged the market); long share 9%. Raw: long 7.91%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.10% | 0.10 | 0.30 |
| mid | 59% | 0.49% | 0.49 | 0.32 |
| high | 29% | 0.24% | 0.27 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.092% | 11.0% | 1742 |
| GME@2004-01-02 | GME | 0.066% | 8.0% | 2285 |
| ZGNX@2010-11-23 | ZGNX | -0.060% | -7.2% | 1574 |
| SRNE@2013-10-25 | SRNE | 0.058% | 6.9% | 885 |
| NCLH@2013-01-18 | NCLH | 0.054% | 6.5% | 2014 |
| ACAD@2004-05-27 | ACAD | -0.052% | -6.2% | 2245 |
| GEB@2004-01-02 | INO | 0.050% | 6.0% | 1305 |
| TRN@2004-01-02 | TRN | 0.049% | 5.9% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.048% | 5.7% | 1574 |
| HAL@2004-01-02 | HAL | 0.046% | 5.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00226 | 230.9% | 0.5223% | 6.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00253 | 172.2% | -0.4352% | -5.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00370 | 87.0% | 0.3216% | 3.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00394 | -81.2% | 0.3197% | 3.8% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00240 | 130.4% | 0.3129% | 3.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00328 | -85.4% | -0.2802% | -3.4% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00250 | 95.2% | 0.2383% | 2.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00333 | 70.5% | -0.2346% | -2.8% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00384 | 56.9% | 0.2188% | 2.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00324 | 64.9% | 0.2100% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 121% of the gross P&L (25% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.91% against 0.94%).
- Against the market: long side 0.16% a year (Sharpe 0.11), short side 0.81% (Sharpe 0.55; positive = its names lagged the market); long share 16%. Raw: long 7.98%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.08% | 0.08 | 0.30 |
| mid | 45% | 0.42% | 0.36 | 0.32 |
| high | 46% | 0.43% | 0.43 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.088% | -9.4% | 1574 |
| NCLH@2013-01-18 | NCLH | 0.072% | 7.6% | 2014 |
| MGNX@2013-10-10 | MGNX | 0.068% | 7.3% | 1742 |
| OKE@2004-01-02 | OKE | 0.063% | 6.7% | 2517 |
| BBG@2004-12-10 | HPR | 0.062% | 6.6% | 1364 |
| AAOI@2013-09-26 | AAOI | 0.059% | 6.3% | 1553 |
| LBTYK@2005-09-07 | LBTYK | 0.059% | 6.3% | 1824 |
| HA@2004-01-02 | HA | -0.056% | -5.9% | 2370 |
| RETA@2016-05-26 | RETA | 0.054% | 5.8% | 838 |
| GEB@2004-01-02 | INO | 0.053% | 5.6% | 1305 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00264 | 230.9% | 0.6106% | 6.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00326 | 172.2% | -0.5614% | -6.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00366 | -81.2% | 0.2972% | 3.2% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00319 | 87.0% | 0.2776% | 3.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00408 | 66.3% | -0.2706% | -2.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00350 | 74.6% | 0.2611% | 2.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00296 | -85.4% | -0.2529% | -2.7% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00384 | 64.9% | 0.2488% | 2.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00436 | 57.0% | 0.2485% | 2.6% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00415 | -57.8% | 0.2399% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.22 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **22,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
