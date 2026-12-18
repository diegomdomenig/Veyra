# r2_fl28_rare_item_reaction_drift__h5

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+5.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.62 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 18% / 17% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.79 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.53 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.27 | 0.19 |
| residual Sharpe after momentum and reversal | 0.62 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.58 |
| rank IC x 100 | 0.21 | 0.15 |
| IC t-stat | 1.91 | 1.43 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.60 |
| Sharpe, gross, best-net half-life | 0.17 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.65 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.54 | **0.62** | -0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.35 | -0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.00 | 0.00 | -0.04 | -0.07 | -0.00 | 0.02 | -0.01 | -0.04 | 0.00 | 0.03 | 0.01 | 0.03 | -0.04 | 0.01 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.51 | 0.27 | -5.82% | 6.02% | 47.8% |
| 2 | -2.59 | 0.47 | -3.70% | 4.12% | 32.7% |
| 5 | -1.79 | 0.54 | -2.27% | 2.71% | 21.5% |
| 10 | -1.24 | 0.51 | -1.46% | 1.80% | 14.3% |
| 20 | -0.87 | 0.41 | -0.98% | 1.21% | 9.6% |
| 40 | -0.71 | 0.25 | -0.82% | 0.86% | 6.8% |
| 60 | -0.66 | 0.17 | -0.78% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.07 | 0.09 | -0.05 | 0.06 | 0.13 | 0.09 | 0.09 | 0.15 | 0.13 | -0.04 | -0.07 | -0.07 | -0.11 | -0.12 | -0.05 | -0.07 | 0.01 | 0.05 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -0.58 | -3.19 | -0.56 | -4.95 | -2.09 | -3.10 |
| 2013 | 0.16 | 0.67 | -2.07 | 0.08 | -4.60 | 0.48 | -0.49 |
| 2014 | 0.38 | 0.51 | -2.53 | 0.37 | -4.37 | 0.88 | -0.07 |
| 2015 | -0.42 | -1.26 | -3.72 | -0.82 | -5.26 | -0.48 | -1.35 |
| 2016 | 0.42 | 1.31 | -1.06 | 1.22 | -2.62 | 0.01 | -0.85 |
| 2017 | 0.51 | 0.46 | -2.19 | -0.41 | -4.61 | 0.22 | -0.71 |
| 2018 | -0.28 | 3.14 | 0.89 | 0.97 | -2.81 | 1.55 | 0.68 |
| 2019 | 0.53 | -0.58 | -2.82 | 0.15 | -3.59 | -0.92 | -1.77 |
| 2020 | 0.46 | 1.16 | -0.56 | 0.79 | -1.83 | 0.82 | 0.25 |
| 2021 | 0.50 | 0.23 | -1.92 | 0.39 | -2.92 | 0.57 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.54

- Top 1% of name-days: 125% of the gross P&L (18% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.73% against 0.69%).
- Against the market: long side -0.07% a year (Sharpe -0.07), short side 0.75% (Sharpe 0.71; positive = its names lagged the market); long share -11%. Raw: long 7.77%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.05% | -0.06 | 0.30 |
| mid | 105% | 0.72% | 0.84 | 0.32 |
| high | 3% | 0.02% | 0.02 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.055% | 8.0% | 1340 |
| RCL@2004-01-02 | RCL | 0.049% | 7.2% | 2517 |
| TRN@2004-01-02 | TRN | 0.049% | 7.1% | 2517 |
| GEB@2004-01-02 | INO | 0.046% | 6.8% | 1305 |
| CADE@2017-04-13 | CADE | 0.045% | 6.5% | 775 |
| LXU@2004-01-02 | LXU | -0.044% | -6.4% | 1592 |
| ARIA@2004-01-02 |  | -0.044% | -6.4% | 1257 |
| ATRA@2014-10-16 | ATRA | 0.041% | 6.0% | 1574 |
| HOC@2004-01-02 | HFC | -0.040% | -5.9% | 2517 |
| PATK@2004-01-02 | PATK | -0.040% | -5.8% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00150 | 230.9% | 0.3464% | 5.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00353 | -85.4% | -0.3013% | -4.4% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00221 | 130.4% | -0.2886% | -4.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00167 | 172.2% | -0.2869% | -4.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00327 | 87.0% | 0.2848% | 4.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00324 | -81.2% | 0.2632% | 3.8% | yes |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00347 | 56.9% | 0.1975% | 2.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00222 | 81.6% | 0.1813% | 2.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00185 | 92.6% | -0.1716% | -2.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00232 | -72.0% | 0.1672% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 209% of the gross P&L (25% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.44% against 0.45%).
- Against the market: long side -0.11% a year (Sharpe -0.08), short side 0.59% (Sharpe 0.41; positive = its names lagged the market); long share -24%. Raw: long 7.71%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.11% | 0.10 | 0.30 |
| mid | 71% | 0.32% | 0.28 | 0.32 |
| high | 5% | 0.02% | 0.02 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.085% | -18.7% | 1574 |
| PCG@2004-01-02 | PCG | 0.078% | 17.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.071% | 15.6% | 1742 |
| RCL@2004-01-02 | RCL | 0.067% | 14.9% | 2517 |
| BBG@2004-12-10 | HPR | 0.063% | 14.0% | 1364 |
| ANF@2004-01-02 | ANF | 0.063% | 13.9% | 2517 |
| OKE@2004-01-02 | OKE | 0.060% | 13.3% | 2517 |
| LBTYK@2005-09-07 | LBTYK | 0.057% | 12.6% | 1824 |
| CADE@2017-04-13 | CADE | 0.055% | 12.2% | 775 |
| PATK@2004-01-02 | PATK | -0.051% | -11.3% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00346 | 172.2% | -0.5960% | -13.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00252 | 230.9% | 0.5808% | 12.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00359 | -81.2% | 0.2912% | 6.4% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00326 | 87.0% | 0.2835% | 6.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00374 | 74.6% | 0.2787% | 6.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00413 | 66.3% | -0.2741% | -6.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00452 | 57.0% | 0.2577% | 5.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00300 | -85.4% | -0.2557% | -5.6% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00374 | 64.9% | -0.2429% | -5.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00413 | -57.8% | 0.2388% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.22 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **21,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
