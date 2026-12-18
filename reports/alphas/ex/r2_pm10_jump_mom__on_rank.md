# r2_pm10_jump_mom__on_rank

Overnight jumps, ranked instead of z-scored (damps extreme scores).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -176% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | 0.10 |
| residual Sharpe after momentum and reversal | -0.01 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.56 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.66 | 1.75 |
| P&L t-stat, gross, unsmoothed | -0.22 | 0.31 |
| Sharpe, gross, best-net half-life | 0.24 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **-0.01** | 0.26 | 0.00 | 0.42 |
| unsmoothed (h0) | -0.08 | -0.14 | 0.14 | -0.06 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.13 | -0.02 | 0.02 | 0.02 | 0.62 | -0.06 | 0.17 | 0.19 | -0.21 | -0.21 | -0.18 | -0.17 | 0.14 | 0.43 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.08 | -1.25% | 0.89% | 7.1% |
| 2 | -0.79 | -0.14 | -1.11% | 0.66% | 5.3% |
| 5 | -0.69 | -0.12 | -1.00% | 0.57% | 4.5% |
| 10 | -0.55 | -0.04 | -0.81% | 0.51% | 4.0% |
| 20 | -0.36 | 0.09 | -0.57% | 0.45% | 3.6% |
| 40 | -0.18 | 0.20 | -0.30% | 0.39% | 3.1% |
| 60 | -0.10 | 0.24 | -0.18% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.12 | 0.10 | 0.10 | 0.09 | 0.10 | 0.11 | 0.09 | 0.09 | 0.09 | 0.10 | 0.12 | 0.11 | 0.12 | 0.11 | 0.12 | 0.13 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.04 | -0.42 | 0.32 | -0.59 | -0.04 | -0.42 |
| 2013 | 0.28 | 1.45 | 1.02 | 1.52 | 0.55 | 1.45 | 1.02 |
| 2014 | 0.30 | -0.74 | -1.14 | 0.61 | -0.31 | -0.74 | -1.14 |
| 2015 | 0.48 | 0.56 | 0.26 | 0.59 | -0.24 | 0.56 | 0.26 |
| 2016 | -0.11 | -2.10 | -2.46 | -1.32 | -2.14 | -2.10 | -2.46 |
| 2017 | 0.31 | 1.05 | 0.71 | 1.15 | 0.18 | 1.05 | 0.71 |
| 2018 | -0.04 | 0.33 | -0.04 | -0.59 | -1.48 | 0.33 | -0.04 |
| 2019 | -0.37 | -0.78 | -1.11 | -1.19 | -1.97 | -0.78 | -1.11 |
| 2020 | -0.20 | -0.43 | -0.74 | -1.51 | -2.14 | -0.43 | -0.74 |
| 2021 | 0.45 | 3.40 | 3.05 | 0.95 | 0.16 | 3.40 | 3.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -176% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.39% against 0.44%).
- Against the market: long side 0.49% a year (Sharpe 0.47), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.34%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.09% | 0.11 | 0.33 |
| mid | 35% | 0.15% | 0.15 | 0.34 |
| high | 45% | 0.20% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.070% | 16.0% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.060% | -13.8% | 2014 |
| NVAX@2004-01-02 | NVAX | 0.047% | 10.8% | 985 |
| MRNA@2018-12-07 | MRNA | 0.041% | 9.4% | 525 |
| PBYI@2012-10-19 | PBYI | -0.032% | -7.3% | 1951 |
| CRC@2014-12-01 | CRC | -0.032% | -7.3% | 943 |
| BE@2018-07-25 | BE | -0.031% | -7.1% | 547 |
| FLGT@2016-09-29 | FLGT | 0.031% | 7.1% | 442 |
| BCEI@2011-12-15 |  | 0.031% | 7.0% | 1590 |
| INHX@2004-06-04 |  | 0.030% | 6.9% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00196 | 281.1% | -0.5505% | -12.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00177 | 199.7% | 0.3536% | 8.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00204 | 140.1% | 0.2863% | 6.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1526% | -3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00116 | 130.0% | -0.1508% | -3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1476% | 3.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00131 | 103.9% | 0.1364% | 3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1336% | -3.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00213 | 61.9% | 0.1318% | 3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1288% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 655% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.14% against -0.11%).
- Against the market: long side 0.20% a year (Sharpe 0.26), short side -0.30% (Sharpe -0.37; positive = its names lagged the market); long share -205%. Raw: long 8.07%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -169% | 0.18% | 0.26 | 0.33 |
| mid | 142% | -0.15% | -0.20 | 0.34 |
| high | 128% | -0.14% | -0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.048% | -45.0% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.042% | 39.2% | 1951 |
| TDSC@2004-01-02 | DDD | 0.037% | -34.7% | 2434 |
| ICPT@2012-10-11 | ICPT | -0.033% | 30.3% | 2014 |
| APA@2004-01-02 | APA | -0.030% | 27.8% | 2496 |
| SFIX@2017-11-17 | SFIX | -0.029% | 26.5% | 796 |
| IHP@2004-01-02 | DIN | 0.027% | -25.2% | 2517 |
| NCLH@2013-01-18 | NCLH | 0.027% | -25.1% | 2014 |
| VSTO@2015-02-10 | VSTO | -0.026% | 24.5% | 1491 |
| BWS@2004-01-02 | CAL | 0.024% | -22.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2936% | 27.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2423% | 22.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00100 | 199.7% | 0.1994% | -18.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00158 | 103.9% | 0.1643% | -15.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00103 | 151.2% | 0.1551% | -14.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00109 | 140.1% | 0.1521% | -14.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1498% | -14.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1397% | 13.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.0996% | -9.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00068 | 146.0% | 0.0990% | -9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.21 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **6,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
