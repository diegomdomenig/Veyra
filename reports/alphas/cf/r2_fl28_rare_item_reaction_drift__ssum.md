# r2_fl28_rare_item_reaction_drift__ssum

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's summed item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; surprisal summed over the filing's items instead of the max; held t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.57** |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.59 / 1.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.66 / 1.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 18% / 12% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 1.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.57 | 1.40 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.49 | 1.31 |
| residual Sharpe after momentum and reversal | 1.59 | 1.35 |
| Sharpe, gross, returns clipped at ±30% | 1.66 | 1.48 |
| rank IC x 100 | 0.24 | 0.19 |
| IC t-stat | 1.05 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.97 |
| Sharpe, gross, best-net half-life | 1.29 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.57 | **1.59** | -0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 1.49 | 1.49 | -0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | -0.11 | -0.09 | -0.03 | -0.04 | -0.05 | 0.05 | -0.07 | 0.12 | 0.19 | 0.13 | 0.13 | 0.10 | -0.16 | 0.09 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 1.49 | -1.39% | 3.42% | 27.1% |
| 2 | -0.27 | 1.57 | -0.40% | 2.50% | 19.9% |
| 5 | -0.13 | 1.44 | -0.18% | 1.93% | 15.3% |
| 10 | 0.01 | 1.32 | 0.01% | 1.41% | 11.2% |
| 20 | 0.22 | 1.29 | 0.25% | 0.99% | 7.9% |
| 40 | 0.10 | 0.97 | 0.11% | 0.74% | 5.8% |
| 60 | -0.11 | 0.64 | -0.13% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.07 | 0.02 | 0.07 | 0.04 | 0.04 | 0.05 | 0.12 | 0.21 | 0.26 | 0.11 | 0.11 | 0.06 | 0.14 | 0.12 | 0.01 | -0.04 | -0.15 | -0.05 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.34 | 1.63 | -0.22 | 1.39 | -0.98 | 1.92 | 0.83 |
| 2023 | 0.13 | 1.51 | -0.31 | 1.58 | -0.82 | 0.68 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.57

- Top 1% of name-days: 77% of the gross P&L (18% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 2.40% against 2.36%).
- Against the market: long side 0.49% a year (Sharpe 0.36), short side 1.80% (Sharpe 1.37; positive = its names lagged the market); long share 22%. Raw: long 1.44%, short 0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.84% | 0.78 | 0.31 |
| mid | 14% | 0.32% | 0.33 | 0.32 |
| high | 51% | 1.19% | 1.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.204% | -8.7% | 314 |
| APPY@2007-08-28 | RIOT | 0.186% | 7.9% | 421 |
| ZYME@2017-04-28 | ZYME | 0.186% | 7.9% | 501 |
| HE@2004-01-02 | HE | -0.165% | -7.0% | 501 |
| INGN@2014-02-14 | INGN | 0.138% | 5.8% | 461 |
| ARVN@2018-09-27 | ARVN | 0.137% | 5.8% | 501 |
| SSTK@2012-10-11 | SSTK | -0.132% | -5.6% | 501 |
| GBT@2015-08-12 |  | 0.131% | 5.5% | 210 |
| MSTR@2004-01-02 | MSTR | 0.129% | 5.5% | 501 |
| CHGG@2013-11-13 | CHGG | -0.116% | -4.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-03 | PING@2019-09-19 | PING | 0.00302 | 60.7% | 0.1835% | 3.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00145 | 124.8% | -0.1805% | -3.9% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00222 | 69.4% | -0.1541% | -3.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00172 | -83.1% | -0.1428% | -3.0% | yes |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00261 | -54.4% | 0.1419% | 3.0% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00257 | -49.9% | -0.1284% | -2.7% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00251 | 50.6% | -0.1270% | -2.7% |  |
| 2022-07-13 | ATRA@2014-10-16 | ATRA | -0.00215 | -55.1% | 0.1182% | 2.5% |  |
| 2022-08-19 | AXSM@2015-11-19 | AXSM | -0.00287 | 40.3% | -0.1158% | -2.5% |  |
| 2022-08-04 | GBT@2015-08-12 | GBT | 0.00279 | 41.4% | 0.1154% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.49

- Top 1% of name-days: 77% of the gross P&L (19% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 2.29% against 2.28%).
- Against the market: long side 1.10% a year (Sharpe 0.76), short side 1.12% (Sharpe 0.78; positive = its names lagged the market); long share 50%. Raw: long 2.03%, short 0.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.46% | 0.40 | 0.31 |
| mid | 23% | 0.52% | 0.51 | 0.32 |
| high | 57% | 1.30% | 1.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYME@2017-04-28 | ZYME | 0.192% | 8.4% | 501 |
| NVAX@2004-01-02 | NVAX | 0.165% | 7.2% | 501 |
| HE@2004-01-02 | HE | -0.164% | -7.2% | 501 |
| KCAC@2020-08-17 | QS | -0.143% | -6.3% | 501 |
| APPY@2007-08-28 | RIOT | 0.142% | 6.2% | 421 |
| ITEK@2015-02-18 | RCKT | -0.140% | -6.1% | 501 |
| ARVN@2018-09-27 | ARVN | 0.140% | 6.1% | 501 |
| INGN@2014-02-14 | INGN | 0.137% | 6.0% | 461 |
| ICPT@2012-10-11 |  | 0.136% | 6.0% | 482 |
| OSTK@2004-01-02 | BYON | 0.135% | 5.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00187 | 124.8% | -0.2337% | -5.2% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00252 | 69.4% | -0.1751% | -3.9% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00269 | 60.7% | 0.1634% | 3.6% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00318 | 50.6% | -0.1611% | -3.6% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00253 | -54.4% | 0.1378% | 3.0% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00295 | -45.6% | 0.1343% | 3.0% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00188 | 68.4% | 0.1286% | 2.8% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | 0.00219 | 55.7% | 0.1219% | 2.7% |  |
| 2022-07-28 | VRX@2004-01-02 | BHC | -0.00292 | -41.2% | 0.1206% | 2.7% |  |
| 2023-08-28 | HE@2004-01-02 | HE | -0.00267 | 44.6% | -0.1193% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.06 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **1,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
