# r2_an33_pt_rev_net_of_price

Target change beyond the price move (Benzinga analyst items, route (c): old target = the same broker's previous valid target within 400 days): e = ln(T / T0) - ln(P[k-1] / P[k0-1]), the change in the broker's stated upside; mean of e over the company's items known in the last 42 sessions, latest per broker; no position without one; gated z.

Family AN, catalogue idea AN33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.18 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.44 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 19% / -210% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.62% / 0.67% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.16 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.08 | 0.11 |
| residual Sharpe after momentum and reversal | 0.18 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.33 |
| rank IC x 100 | 0.09 | 0.02 |
| IC t-stat | 0.69 | 0.11 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.18 |
| Sharpe, gross, best-net half-life | 0.04 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.05 |
| best-net half-life | 5 | 5 |
| style R² | 0.35 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.11 | **0.18** | -0.22 | 0.13 | 0.21 |
| unsmoothed (h0) | 0.08 | 0.16 | -0.22 | 0.13 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.43 | 0.39 | 0.16 | 0.02 | 0.02 | 0.22 | -0.40 | -0.25 | 0.10 | -0.33 | -0.01 | 0.05 | -0.22 | -0.02 | 0.19 | 0.35 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.08 | -1.60% | 1.59% | 12.7% |
| 2 | -0.37 | 0.11 | -1.07% | 1.12% | 8.9% |
| 5 | -0.37 | 0.04 | -1.05% | 0.92% | 7.3% |
| 10 | -0.49 | -0.13 | -1.39% | 0.78% | 6.2% |
| 20 | -0.63 | -0.32 | -1.82% | 0.66% | 5.2% |
| 40 | -0.73 | -0.46 | -2.21% | 0.57% | 4.5% |
| 60 | -0.60 | -0.35 | -1.83% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.06 | 0.07 | 0.07 | 0.09 | 0.11 | 0.10 | 0.11 | 0.10 | 0.06 | 0.07 | 0.05 | 0.02 | -0.01 | 0.01 | -0.01 | 0.00 | -0.05 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.15 | 0.72 | 0.25 | 0.92 | 0.31 | 0.40 | -0.00 |
| 2023 | 0.04 | -0.54 | -1.02 | -0.82 | -1.47 | -0.34 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.11

- Top 1% of name-days: 280% of the gross P&L (19% of the absolute contributions); top 10 names: -210%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.19% against 0.30%).
- Against the market: long side -0.05% a year (Sharpe -0.01), short side 0.30% (Sharpe 0.10; positive = its names lagged the market); long share -20%. Raw: long 0.88%, short -0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -378% | -1.15% | -0.71 | 0.28 |
| mid | 143% | 0.44% | 0.28 | 0.37 |
| high | 335% | 1.02% | 0.68 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.379% | -124.2% | 81 |
| MARA@2014-07-28 | MARA | 0.302% | 99.0% | 481 |
| CVNA@2017-04-28 | CVNA | -0.279% | -91.6% | 481 |
| RSVA@2021-01-05 | ENVX | 0.273% | 89.6% | 458 |
| IMGN@2004-01-02 | IMGN | -0.272% | -89.2% | 200 |
| ZYME@2017-04-28 | ZYME | -0.265% | -86.9% | 501 |
| BBBY@2004-01-02 | BBBY | 0.257% | 84.4% | 190 |
| FRC@2010-12-09 |  | -0.252% | -82.5% | 333 |
| FATE@2013-10-01 | FATE | -0.228% | -74.7% | 376 |
| KOD@2018-10-04 | KOD | 0.201% | 65.9% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00322 | 259.7% | -0.8353% | -137.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00335 | 135.8% | -0.4552% | -75.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00187 | 198.9% | -0.3711% | -61.2% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00371 | -80.4% | 0.2984% | 49.2% | yes |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00315 | 81.7% | 0.2571% | 42.4% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00380 | 66.3% | 0.2519% | 41.6% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00250 | 92.9% | 0.2320% | 38.3% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00326 | 69.3% | -0.2257% | -37.2% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00255 | 87.8% | 0.2242% | 37.0% |  |
| 2022-06-27 | AXSM@2015-11-19 | AXSM | -0.00410 | 51.4% | -0.2106% | -34.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 432% of the gross P&L (16% of the absolute contributions); top 10 names: -427%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.15% against 0.25%).
- Against the market: long side 0.17% a year (Sharpe 0.04), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 85%. Raw: long 1.10%, short -0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -408% | -1.01% | -0.61 | 0.27 |
| mid | 182% | 0.45% | 0.28 | 0.37 |
| high | 326% | 0.81% | 0.52 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.363% | -146.4% | 65 |
| MARA@2014-07-28 | MARA | 0.306% | 123.3% | 386 |
| CVNA@2017-04-28 | CVNA | -0.301% | -121.5% | 481 |
| RSVA@2021-01-05 | ENVX | 0.296% | 119.2% | 359 |
| FRC@2010-12-09 |  | -0.283% | -114.1% | 310 |
| ZYME@2017-04-28 | ZYME | -0.268% | -108.2% | 305 |
| IMGN@2004-01-02 | IMGN | -0.262% | -105.5% | 200 |
| BBBY@2004-01-02 | BBBY | 0.262% | 105.4% | 179 |
| RETA@2016-05-26 |  | -0.223% | -90.0% | 306 |
| FATE@2013-10-01 | FATE | -0.221% | -88.9% | 309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00317 | 259.7% | -0.8222% | -166.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00270 | 198.9% | -0.5373% | -108.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00318 | 135.8% | -0.4319% | -87.6% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00377 | -80.4% | 0.3031% | 61.5% | yes |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00373 | 66.3% | 0.2471% | 50.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00296 | 81.7% | 0.2420% | 49.1% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00243 | 92.9% | 0.2261% | 45.9% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00319 | 69.3% | -0.2214% | -44.9% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00249 | 87.8% | 0.2185% | 44.3% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.00351 | -60.9% | -0.2137% | -43.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.07 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **7,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
