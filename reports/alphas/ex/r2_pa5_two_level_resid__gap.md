# r2_pa5_two_level_resid__gap

Minus the 5-session sum of the PCA residual less its cluster's leave-one-out mean (gamma fixed at 1, the gap to the cluster) over sd.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.12** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.97 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.18 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 0.86% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.91 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.87 |
| residual Sharpe after momentum and reversal | 0.97 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.95 |
| rank IC x 100 | -0.05 | -0.04 |
| IC t-stat | -0.50 | -0.36 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.87 |
| Sharpe, gross, best-net half-life | 0.83 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.12 | **0.97** | -0.11 | 0.50 | 0.59 |
| unsmoothed (h0) | 0.95 | 0.57 | -0.01 | 0.56 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | -0.02 | -0.11 | 0.08 | 0.24 | -0.46 | -0.49 | -0.10 | -0.33 | 0.21 | 0.31 | 0.20 | 0.22 | -0.07 | 0.61 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 0.95 | -5.29% | 7.32% | 58.1% |
| 2 | -0.73 | 1.08 | -1.77% | 4.14% | 32.9% |
| 5 | -0.17 | 1.12 | -0.42% | 2.98% | 23.7% |
| 10 | 0.10 | 1.06 | 0.25% | 2.25% | 17.9% |
| 20 | 0.12 | 0.83 | 0.33% | 1.67% | 13.3% |
| 40 | 0.03 | 0.55 | 0.09% | 1.26% | 10.0% |
| 60 | -0.03 | 0.41 | -0.10% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | 0.01 | -0.03 | -0.04 | -0.03 | 0.01 | 0.03 | 0.07 | 0.08 | 0.11 | 0.05 | 0.03 | -0.01 | -0.04 | -0.03 | -0.12 | -0.22 | -0.20 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.07 | -0.11 | 2.93 | -3.43 | 2.36 | 1.41 |
| 2013 | 0.01 | 0.71 | -1.88 | 1.43 | -5.60 | 0.17 | -1.00 |
| 2014 | -0.05 | 1.61 | -0.46 | 0.51 | -4.62 | 0.93 | -0.19 |
| 2015 | 0.01 | 0.45 | -1.50 | 1.32 | -4.11 | -0.77 | -1.63 |
| 2016 | -0.57 | 1.73 | -0.27 | -0.76 | -5.83 | 2.21 | 1.25 |
| 2017 | 0.22 | 0.83 | -1.71 | 1.36 | -5.45 | 0.44 | -0.75 |
| 2018 | 0.07 | 0.04 | -2.09 | 1.61 | -3.79 | -1.11 | -2.06 |
| 2019 | -0.54 | 1.17 | -0.84 | -0.70 | -6.30 | 1.74 | 0.83 |
| 2020 | 0.13 | 1.59 | 1.05 | 1.74 | 0.45 | 1.33 | 0.99 |
| 2021 | -0.13 | 2.03 | 0.80 | 1.16 | -1.80 | 1.07 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.12

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.86% against 2.82%).
- Against the market: long side 1.51% a year (Sharpe 1.12), short side 1.31% (Sharpe 1.02; positive = its names lagged the market); long share 54%. Raw: long 9.39%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.37% | 0.37 | 0.33 |
| mid | 47% | 1.33% | 1.23 | 0.33 |
| high | 40% | 1.12% | 1.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 1.3% | 1994 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.2% | 2502 |
| MGNX@2013-10-10 | MGNX | 0.031% | 1.1% | 1471 |
| TDSC@2004-01-02 | DDD | -0.028% | -1.0% | 2390 |
| PCR@2004-01-02 | TPC | 0.028% | 1.0% | 2517 |
| UAUA@2006-02-02 | UAL | 0.028% | 1.0% | 2517 |
| BTE@2006-03-27 | BTE | -0.027% | -1.0% | 943 |
| INSP@2004-01-02 | BCOR | -0.026% | -0.9% | 2431 |
| X@2004-01-02 | X | -0.025% | -0.9% | 2517 |
| MTW@2004-01-02 | MTW | 0.025% | 0.9% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1851% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00164 | 112.4% | -0.1843% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00154 | 109.7% | 0.1687% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1493% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 130.4% | 0.1438% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00147 | 95.9% | 0.1406% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00185 | 74.6% | 0.1379% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1338% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1311% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1259% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.29% against 2.28%).
- Against the market: long side 1.19% a year (Sharpe 0.93), short side 1.10% (Sharpe 0.90; positive = its names lagged the market); long share 52%. Raw: long 9.07%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.48% | 0.49 | 0.33 |
| mid | 41% | 0.93% | 0.85 | 0.33 |
| high | 38% | 0.88% | 0.89 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.029% | 1.3% | 1461 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.2% | 2365 |
| CWEI@2004-01-02 |  | -0.028% | -1.2% | 1338 |
| GCO@2004-01-02 | GCO | 0.027% | 1.2% | 2453 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.2% | 876 |
| TEX@2004-01-02 | TEX | 0.025% | 1.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 1.1% | 1989 |
| SGMS@2004-01-02 | SGMS | -0.025% | -1.1% | 2517 |
| MTW@2004-01-02 | MTW | 0.024% | 1.1% | 2328 |
| VECO@2004-01-02 | VECO | 0.023% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00075 | 230.9% | 0.1742% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1621% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1431% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00114 | 109.7% | 0.1249% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1133% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00058 | 193.5% | 0.1127% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00092 | 119.6% | 0.1100% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00114 | 95.2% | -0.1081% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00074 | 145.0% | 0.1080% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00087 | 121.7% | 0.1058% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.02 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **10,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
