# r2_fq83_knn_peer_value_gap__kmeans

Median ln(EV / gross profit) of the firm's k-means cluster (30 clusters in the same feature space, refitted monthly) less its own (variant e).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 341% / 12% / -169% |
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -2.73 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0046 / -2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / -1.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.20 |
| residual Sharpe after momentum and reversal | 0.46 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.15 |
| rank IC x 100 | -0.45 | -0.64 |
| IC t-stat | -2.73 | -3.08 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.63 |
| Sharpe, gross, best-net half-life | 0.05 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.03 |
| best-net half-life | 2 | 0 |
| style R² | 0.68 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.46** | -0.47 | 0.07 | 0.49 |
| unsmoothed (h0) | 0.13 | 0.46 | -0.47 | 0.07 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | -0.32 | -0.06 | 0.09 | 0.00 | -0.69 | -0.02 | -0.50 | -0.05 | 0.38 | 0.41 | 0.43 | 0.39 | -0.33 | 0.68 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.13 | -0.60% | 0.74% | 5.9% |
| 2 | -0.19 | 0.05 | -0.58% | 0.49% | 3.9% |
| 5 | -0.26 | -0.05 | -0.82% | 0.42% | 3.3% |
| 10 | -0.30 | -0.10 | -0.93% | 0.36% | 2.9% |
| 20 | -0.30 | -0.12 | -0.94% | 0.32% | 2.5% |
| 40 | -0.33 | -0.15 | -1.00% | 0.29% | 2.3% |
| 60 | -0.32 | -0.14 | -0.97% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.47 | -0.49 | -0.51 | -0.52 | -0.52 | -0.52 | -0.52 | -0.53 | -0.52 | -0.53 | -0.54 | -0.55 | -0.54 | -0.54 | -0.55 | -0.56 | -0.56 | -0.56 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.69 | 0.22 | 0.69 | 0.22 | 0.61 | 0.26 |
| 2013 | 0.31 | 1.21 | 0.68 | 1.21 | 0.68 | 1.09 | 0.69 |
| 2014 | 0.35 | 1.08 | 0.59 | 1.08 | 0.59 | 1.16 | 0.81 |
| 2015 | -0.95 | -0.32 | -0.72 | -0.32 | -0.72 | -0.50 | -0.78 |
| 2016 | 0.48 | 1.90 | 1.49 | 1.90 | 1.49 | 1.95 | 1.66 |
| 2017 | -0.75 | -0.34 | -0.78 | -0.34 | -0.78 | -0.55 | -0.88 |
| 2018 | -1.13 | -1.08 | -1.43 | -1.08 | -1.43 | -1.23 | -1.49 |
| 2019 | -1.30 | -0.68 | -0.96 | -0.68 | -0.96 | -0.59 | -0.80 |
| 2020 | -1.50 | -1.04 | -1.26 | -1.04 | -1.26 | -1.28 | -1.44 |
| 2021 | 0.14 | 1.40 | 1.17 | 1.40 | 1.17 | 1.37 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 341% of the gross P&L (12% of the absolute contributions); top 10 names: -169%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.26% against 0.39%).
- Against the market: long side 1.38% a year (Sharpe 0.88), short side -0.99% (Sharpe -0.38; positive = its names lagged the market); long share 350%. Raw: long 9.26%, short -8.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 234% | 0.91% | 0.86 | 0.33 |
| mid | -30% | -0.12% | -0.08 | 0.33 |
| high | -104% | -0.41% | -0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.076% | -19.4% | 843 |
| POOL@2004-01-02 | POOL | -0.070% | -18.0% | 2517 |
| AAON@2004-01-02 | AAON | -0.070% | -17.9% | 2455 |
| DXCM@2005-04-14 | DXCM | -0.068% | -17.4% | 2416 |
| TWP@2004-01-02 | TREX | -0.065% | -16.6% | 2455 |
| ENPH@2012-03-30 | ENPH | -0.065% | -16.5% | 891 |
| DPZ@2004-07-13 | DPZ | -0.064% | -16.3% | 2477 |
| MPWR@2004-11-19 | MPWR | -0.061% | -15.7% | 2455 |
| WING@2015-06-12 | WING | -0.061% | -15.7% | 1366 |
| FIVE@2012-07-19 | FIVE | -0.060% | -15.3% | 2099 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00250 | 170.8% | 0.4270% | 11.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00174 | 130.0% | 0.2266% | 5.8% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00493 | 38.4% | -0.1896% | -4.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00108 | 172.2% | 0.1867% | 4.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00247 | -73.5% | 0.1818% | 4.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00190 | 87.7% | 0.1664% | 4.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00216 | 68.6% | -0.1483% | -3.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00270 | 54.5% | 0.1472% | 3.8% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | -0.00256 | -56.4% | 0.1443% | 3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00123 | 112.4% | 0.1387% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.55 | -0.71 |

## Trials

Trials in this window, every evaluation counted: **80,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
