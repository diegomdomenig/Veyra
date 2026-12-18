# r2_ea19_streak_break__fade21_beat

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session, against 0 for the rest of the universe; the broken miss runs only (short side); held 21 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -188% / 24% / -4% |
| rank IC (1 session ahead), mean | -0.0080 |
| IC information ratio, annualised | -1.28 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0048 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.94% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | -0.17 |
| residual Sharpe after momentum and reversal | 0.47 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.41 |
| rank IC x 100 | -0.80 | -0.75 |
| IC t-stat | -1.76 | -1.85 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.55 |
| Sharpe, gross, best-net half-life | 0.47 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.47** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.01 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.01 | -0.01 | 0.03 | 0.03 | 0.09 | 0.03 | 0.18 | -0.10 | -0.04 | -0.13 | -0.03 | -0.14 | 0.02 | 0.07 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.06 | -0.71% | 0.56% | 4.5% |
| 2 | -0.50 | -0.22 | -0.98% | 0.48% | 3.8% |
| 5 | -0.42 | -0.16 | -0.90% | 0.48% | 3.8% |
| 10 | -0.26 | -0.01 | -0.64% | 0.50% | 4.0% |
| 20 | -0.12 | 0.12 | -0.34% | 0.51% | 4.1% |
| 40 | 0.05 | 0.29 | 0.10% | 0.29% | 2.3% |
| 60 | 0.21 | 0.47 | 0.39% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.80 | -0.88 | -0.44 | -0.51 | -0.59 | -0.46 | -0.25 | -0.49 | -0.37 | -0.38 | -0.17 | -0.39 | 0.01 | 0.20 | 0.30 | 0.22 | 0.02 | 0.14 | 0.08 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -2.21 | -0.71 | -0.91 | -1.36 | -1.72 | -0.71 | -0.91 |
| 2014 | -1.92 | -0.52 | -0.85 | -0.38 | -0.92 | -0.52 | -0.85 |
| 2015 | 0.16 | 1.51 | 1.25 | 0.46 | 0.05 | 1.51 | 1.25 |
| 2016 | -0.30 | -1.29 | -1.58 | -1.91 | -2.37 | -1.29 | -1.58 |
| 2017 | -1.92 | 0.23 | -0.05 | -0.71 | -1.36 | 0.23 | -0.05 |
| 2018 | 0.24 | 1.61 | 1.29 | -0.04 | -0.62 | 1.61 | 1.29 |
| 2019 | -1.84 | 0.66 | 0.35 | -0.23 | -0.78 | 0.66 | 0.35 |
| 2020 | 1.20 | 1.23 | 0.98 | 1.61 | 1.31 | 1.23 | 0.98 |
| 2021 | -3.92 | 0.74 | 0.48 | -0.24 | -0.41 | 0.74 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -188% of the gross P&L (24% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.77% against 0.86%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side 0.94% (Sharpe 0.46; positive = its names lagged the market); long share -8%. Raw: long 5.66%, short -4.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.06% | 0.05 | 0.32 |
| mid | 77% | 0.67% | 0.52 | 0.28 |
| high | 15% | 0.13% | 0.15 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CATS@2017-04-26 | OTRK | 0.177% | 20.5% | 289 |
| TROX@2012-06-18 | TROX | -0.164% | -19.0% | 1538 |
| SZI@2004-05-12 | XPO | -0.133% | -15.4% | 2051 |
| VSTM@2012-01-27 | VSTM | 0.128% | 14.9% | 99 |
| SGRY@2015-10-01 | SGRY | -0.121% | -14.0% | 464 |
| HRIw@2016-06-20 | HRI | -0.110% | -12.7% | 1104 |
| RBCN@2007-11-16 | RBCN | 0.095% | 11.0% | 225 |
| BCEI@2011-12-15 |  | 0.093% | 10.8% | 1309 |
| RGLS@2012-10-04 | RGLS | 0.085% | 9.9% | 342 |
| TTPH@2013-03-20 | TTPH | -0.085% | -9.8% | 328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-01 | CATS@2017-04-26 | OTRK | -0.02082 | -46.4% | 0.9649% | 11.2% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | -0.02237 | 38.7% | -0.8666% | -10.0% |  |
| 2017-02-21 | TROX@2012-06-18 | TROX | -0.02126 | 35.0% | -0.7446% | -8.6% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00876 | -72.3% | 0.6336% | 7.3% |  |
| 2018-09-25 | VSTM@2012-01-27 | VSTM | -0.02350 | -20.0% | 0.4695% | 5.4% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01047 | -44.5% | 0.4661% | 5.4% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | -0.00653 | 62.4% | -0.4076% | -4.7% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | -0.00811 | 49.6% | -0.4022% | -4.7% |  |
| 2021-01-26 | CATS@2017-04-26 | OTRK | -0.02070 | 19.2% | -0.3977% | -4.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00459 | 84.4% | -0.3868% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 1078% of the gross P&L (46% of the absolute contributions); top 10 names: -538%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.10%).
- Against the market: long side -0.08% a year (Sharpe -0.09), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 87%. Raw: long 1.27%, short -1.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 420% | -0.42% | -0.34 | 0.07 |
| mid | -590% | 0.59% | 0.50 | 0.07 |
| high | 270% | -0.27% | -0.35 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DRNA@2014-01-30 | DRNA | -0.210% | 209.9% | 154 |
| PETD@2004-01-02 | PDCE | 0.139% | -139.2% | 485 |
| GPRE@2006-03-15 | GPRE | 0.130% | -130.4% | 425 |
| AGIO@2013-07-24 | AGIO | -0.112% | 112.2% | 436 |
| FATE@2013-10-01 | FATE | 0.110% | -110.5% | 154 |
| AGS@2018-01-26 | AGS | 0.098% | -98.2% | 59 |
| SN@2011-12-14 | SN | 0.098% | -98.2% | 228 |
| DAR@2004-01-02 | DAR | 0.096% | -96.3% | 485 |
| CXO@2007-08-03 | CXO | 0.095% | -94.6% | 453 |
| XOG@2016-10-12 | XOG | 0.093% | -92.6% | 88 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.02703 | 78.7% | -2.1279% | 213.2% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.01950 | -48.2% | 0.9406% | -94.2% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.02038 | -43.2% | 0.8794% | -88.1% |  |
| 2014-11-28 | SN@2011-12-14 | SN | -0.02208 | -29.5% | 0.6510% | -65.2% |  |
| 2020-03-10 | GLNG@2004-01-02 | GLNG | -0.02215 | 27.3% | -0.6039% | 60.5% |  |
| 2020-03-12 | XENT@2014-07-24 | XENT | -0.02213 | -26.0% | 0.5744% | -57.5% |  |
| 2020-03-12 | AGS@2018-01-26 | AGS | -0.02053 | -24.9% | 0.5112% | -51.2% |  |
| 2020-11-09 | DK@2006-05-04 | DK | -0.01620 | 31.5% | -0.5107% | 51.2% |  |
| 2020-05-14 | CTMX@2015-10-08 | CTMX | -0.01361 | -36.1% | 0.4910% | -49.2% |  |
| 2016-11-30 | WPXw@2011-12-12 | WPX | -0.01715 | 27.6% | -0.4731% | 47.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.86 | -0.55 | -0.75 |

## Trials

Trials in this window, every evaluation counted: **50,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
