# r2_fs77_cfo_reclass_up__q_up_t10

Interim upward leg, threshold 0.1% of assets.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.81 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.73 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 49% / 46% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.43 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 2.50% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 1.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.60 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.60 |
| residual Sharpe after momentum and reversal | 0.81 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.56 |
| rank IC x 100 | -0.25 | 0.01 |
| IC t-stat | -0.43 | 0.03 |
| P&L t-stat, gross, unsmoothed | 1.07 | 0.89 |
| Sharpe, gross, best-net half-life | 0.77 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.46 |
| best-net half-life | 2 | 0 |
| style R² | 0.14 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.77 | **0.81** | -0.07 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.79 | -0.08 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.16 | 0.07 | 0.05 | -0.03 | 0.09 | -0.08 | 0.10 | 0.08 | -0.14 | -0.08 | -0.22 | -0.20 | -0.25 | -0.04 | 0.14 | 1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.75 | 2.37% | 0.52% | 4.1% |
| 2 | 0.60 | 0.77 | 2.50% | 0.44% | 3.5% |
| 5 | 0.58 | 0.74 | 2.39% | 0.41% | 3.3% |
| 10 | 0.49 | 0.65 | 2.00% | 0.40% | 3.1% |
| 20 | 0.34 | 0.50 | 1.33% | 0.38% | 3.0% |
| 40 | 0.12 | 0.28 | 0.44% | 0.37% | 2.9% |
| 60 | -0.04 | 0.13 | -0.13% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.21 | -0.16 | -0.17 | -0.18 | -0.20 | -0.16 | -0.17 | -0.17 | -0.26 | -0.24 | -0.16 | -0.19 | -0.16 | -0.15 | -0.11 | -0.20 | -0.14 | -0.16 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.94 | 0.62 | 0.44 | 0.54 | 0.34 | 0.62 | 0.44 |
| 2023 | 0.45 | 0.90 | 0.75 | 0.93 | 0.76 | 0.90 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.77

- Top 1% of name-days: 84% of the gross P&L (49% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.91% against 3.19%).
- Against the market: long side 1.48% a year (Sharpe 0.53), short side 1.61% (Sharpe 0.34; positive = its names lagged the market); long share 48%. Raw: long 2.41%, short 0.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 127% | 4.04% | 1.54 | 0.35 |
| mid | 34% | 1.08% | 0.44 | 0.27 |
| high | -61% | -1.94% | -0.64 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | -1.666% | -52.2% | 438 |
| EB@2018-09-20 | EB | 1.373% | 43.0% | 501 |
| LOB@2015-07-23 | LOB | 1.114% | 34.9% | 500 |
| CATS@2017-04-26 | OTRK | 0.702% | 22.0% | 21 |
| WAL@2005-06-30 | WAL | -0.639% | -20.0% | 501 |
| FLYW@2021-05-26 | FLYW | -0.600% | -18.8% | 397 |
| APLD@2022-04-13 | APLD | 0.585% | 18.3% | 85 |
| PVH@2004-01-02 | PVH | 0.579% | 18.2% | 501 |
| ARNC@2020-04-01 |  | 0.521% | 16.3% | 419 |
| FNC@2004-01-02 | SSB | -0.509% | -15.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.03644 | 49.2% | -1.7939% | -28.3% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.03595 | -47.1% | 1.6919% | 26.7% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.03605 | -38.5% | 1.3863% | 21.9% |  |
| 2023-04-19 | WAL@2005-06-30 | WAL | -0.03565 | 24.1% | -0.8596% | -13.6% |  |
| 2023-03-10 | WAL@2005-06-30 | WAL | -0.03600 | -20.9% | 0.7517% | 11.9% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.03047 | -24.5% | 0.7476% | 11.8% |  |
| 2023-03-14 | LOB@2015-07-23 | LOB | -0.03579 | -18.0% | 0.6426% | 10.1% |  |
| 2023-07-25 | VTNR@2013-02-13 | VTNR | -0.02561 | -24.1% | 0.6178% | 9.7% |  |
| 2022-11-10 | SQ@2015-11-19 | SQ | -0.03348 | 17.8% | -0.5964% | -9.4% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.02375 | 24.5% | -0.5817% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 100% of the gross P&L (50% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.88% against 3.14%).
- Against the market: long side 1.16% a year (Sharpe 0.41), short side 1.89% (Sharpe 0.39; positive = its names lagged the market); long share 38%. Raw: long 2.08%, short 1.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 4.11% | 1.54 | 0.35 |
| mid | 35% | 1.11% | 0.44 | 0.27 |
| high | -66% | -2.08% | -0.68 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | -1.703% | -54.2% | 438 |
| EB@2018-09-20 | EB | 1.385% | 44.1% | 501 |
| LOB@2015-07-23 | LOB | 1.101% | 35.1% | 500 |
| CATS@2017-04-26 | OTRK | 0.702% | 22.4% | 21 |
| WAL@2005-06-30 | WAL | -0.619% | -19.7% | 501 |
| APLD@2022-04-13 | APLD | 0.593% | 18.9% | 85 |
| ARNC@2020-04-01 |  | 0.591% | 18.8% | 419 |
| FLYW@2021-05-26 | FLYW | -0.587% | -18.7% | 397 |
| CRK@2004-01-02 | CRK | 0.532% | 16.9% | 501 |
| PVH@2004-01-02 | PVH | 0.524% | 16.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | WAL@2005-06-30 | WAL | -0.03723 | 49.2% | -1.8331% | -29.4% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | -0.03596 | -47.1% | 1.6925% | 27.1% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | -0.03726 | -38.5% | 1.4325% | 23.0% |  |
| 2023-04-19 | WAL@2005-06-30 | WAL | -0.03565 | 24.1% | -0.8597% | -13.8% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.03294 | -24.5% | 0.8082% | 12.9% |  |
| 2023-03-10 | WAL@2005-06-30 | WAL | -0.03602 | -20.9% | 0.7521% | 12.0% |  |
| 2023-03-14 | LOB@2015-07-23 | LOB | -0.03580 | -18.0% | 0.6428% | 10.3% |  |
| 2022-11-10 | SQ@2015-11-19 | SQ | -0.03494 | 17.8% | -0.6224% | -10.0% |  |
| 2023-07-25 | VTNR@2013-02-13 | VTNR | -0.02561 | -24.1% | 0.6179% | 9.9% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.02374 | 24.5% | -0.5813% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.21 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **3,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
