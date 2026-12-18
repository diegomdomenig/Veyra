# r2_pa25_cluster_rel_rev

Minus the 60-session OU s-score of the gap between the stock's market residual e^mkt and its residual-correlation cluster's leave-one-out mean (clusters of ~12, frozen), half-life <= 15; bars to t-1.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.54 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 13% / -4% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.46% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 1.55% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.31 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.31 |
| residual Sharpe after momentum and reversal | 1.54 | -0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.27 |
| rank IC x 100 | -0.27 | -0.28 |
| IC t-stat | -1.11 | -0.96 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.46 |
| Sharpe, gross, best-net half-life | 0.78 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **1.54** | -0.44 | 0.10 | 0.63 |
| unsmoothed (h0) | 0.33 | 0.31 | -0.03 | 0.44 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.42 | 0.38 | -0.03 | 0.00 | -0.01 | 0.43 | -0.72 | -0.16 | 0.03 | -0.48 | 0.12 | 0.01 | -0.12 | -0.06 | -0.02 | 0.70 | 1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.33 | -4.65% | 5.20% | 41.3% |
| 2 | -0.78 | 0.31 | -1.88% | 2.37% | 18.8% |
| 5 | -0.45 | 0.33 | -1.07% | 1.61% | 12.8% |
| 10 | 0.02 | 0.60 | 0.04% | 1.18% | 9.4% |
| 20 | 0.23 | 0.63 | 0.63% | 0.84% | 6.7% |
| 40 | 0.37 | 0.68 | 1.10% | 0.66% | 5.2% |
| 60 | 0.49 | 0.78 | 1.46% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.24 | -0.28 | -0.24 | -0.28 | -0.23 | -0.26 | -0.16 | -0.20 | -0.09 | -0.12 | -0.03 | -0.00 | -0.02 | -0.01 | -0.06 | -0.14 | -0.14 | 0.03 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.42 | 0.70 | 0.44 | -0.20 | -2.15 | 0.70 | 0.44 |
| 2023 | -0.12 | 0.92 | 0.59 | 1.09 | -1.64 | 0.92 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: 105% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.16% against 2.31%).
- Against the market: long side 0.76% a year (Sharpe 0.40), short side 1.55% (Sharpe 1.08; positive = its names lagged the market); long share 33%. Raw: long 1.68%, short 0.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.12% | 0.09 | 0.34 |
| mid | 28% | 0.65% | 0.45 | 0.34 |
| high | 67% | 1.55% | 1.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.280% | 12.1% | 78 |
| RETA@2016-05-26 |  | -0.244% | -10.6% | 439 |
| IMGN@2004-01-02 | IMGN | 0.235% | 10.2% | 199 |
| RXDX@2021-03-12 |  | 0.192% | 8.3% | 184 |
| HYFM@2020-12-10 | HYFM | -0.163% | -7.0% | 125 |
| FRC@2010-12-09 |  | 0.143% | 6.2% | 333 |
| SHC@2020-11-20 | SHC | -0.142% | -6.1% | 276 |
| NNOX@2020-08-21 | NNOX | -0.132% | -5.7% | 120 |
| MOTV@2021-02-01 | FRGE | -0.130% | -5.6% | 60 |
| VRM@2020-06-09 | VRM | -0.128% | -5.5% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00235 | 259.7% | 0.6094% | 13.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00222 | 165.7% | 0.3684% | 8.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00179 | 198.9% | -0.3553% | -7.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00211 | 135.8% | 0.2871% | 6.2% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00288 | 99.7% | -0.2868% | -6.2% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | -0.00271 | 69.3% | -0.1880% | -4.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00199 | 82.0% | 0.1630% | 3.5% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00320 | -49.9% | -0.1598% | -3.5% |  |
| 2023-08-09 | NVEI@2021-10-06 | NVEI | -0.00304 | -39.4% | 0.1197% | 2.6% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00249 | -45.6% | -0.1137% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 170% of the gross P&L (10% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.65% against 0.80%).
- Against the market: long side 0.64% a year (Sharpe 0.46), short side 0.15% (Sharpe 0.11; positive = its names lagged the market); long share 80%. Raw: long 1.58%, short -0.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.30% | 0.28 | 0.34 |
| mid | 82% | 0.65% | 0.58 | 0.33 |
| high | -20% | -0.16% | -0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.131% | -16.4% | 292 |
| FVRR@2019-06-13 | FVRR | 0.113% | 14.1% | 422 |
| RETA@2016-05-26 | RETA | 0.110% | 13.8% | 317 |
| PRVB@2018-07-24 | PRVB | 0.110% | 13.7% | 55 |
| FHC@2007-07-09 | VERU | 0.095% | 11.9% | 150 |
| ZYME@2017-04-28 | ZYME | 0.091% | 11.5% | 378 |
| TRUP@2014-07-18 | TRUP | 0.091% | 11.4% | 415 |
| NBR@2004-01-02 | NBR | 0.089% | 11.2% | 343 |
| ACXM@2004-01-02 | RAMP | -0.087% | -10.9% | 345 |
| AI@2020-12-09 | AI | -0.086% | -10.8% | 374 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00135 | 198.9% | 0.2677% | 16.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00085 | 259.7% | 0.2201% | 13.9% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00134 | 82.0% | 0.1097% | 6.9% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00183 | -53.6% | 0.0978% | 6.2% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00126 | -70.5% | -0.0886% | -5.6% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00087 | 99.7% | -0.0866% | -5.5% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00107 | 79.2% | -0.0846% | -5.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00075 | 109.2% | 0.0823% | 5.2% |  |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | -0.00171 | -45.0% | 0.0770% | 4.9% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00091 | 81.8% | -0.0745% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.37 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **3,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
