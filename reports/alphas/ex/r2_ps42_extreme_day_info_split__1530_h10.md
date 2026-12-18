# r2_ps42_extreme_day_info_split__1530_h10

__1530 carried 10 sessions.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.86 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | 0.06 |
| residual Sharpe after momentum and reversal | -0.09 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.54 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.86 | 1.80 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.18 |
| Sharpe, gross, best-net half-life | 0.34 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **-0.09** | 0.12 | 0.20 | 0.24 |
| unsmoothed (h0) | 0.05 | -0.33 | 0.17 | 0.46 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.10 | 0.07 | -0.09 | 0.04 | 0.16 | 0.30 | -0.41 | 0.17 | 0.04 | -0.09 | 0.01 | 0.10 | 0.02 | 0.14 | 0.32 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.05 | -5.38% | 5.35% | 42.4% |
| 2 | -0.85 | 0.06 | -3.12% | 3.07% | 24.4% |
| 5 | -0.74 | 0.01 | -2.19% | 1.98% | 15.7% |
| 10 | -0.53 | 0.11 | -1.27% | 1.29% | 10.2% |
| 20 | -0.30 | 0.21 | -0.63% | 0.83% | 6.6% |
| 40 | -0.12 | 0.31 | -0.23% | 0.58% | 4.6% |
| 60 | -0.05 | 0.34 | -0.09% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.16 | 0.11 | 0.12 | 0.15 | 0.10 | 0.07 | 0.09 | 0.08 | 0.07 | 0.06 | -0.02 | -0.02 | -0.01 | 0.01 | 0.03 | 0.05 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.70 | 0.08 | -1.39 | -3.14 | 0.70 | 0.08 |
| 2013 | 0.22 | 0.26 | -0.43 | 3.20 | 0.97 | 0.26 | -0.43 |
| 2014 | -0.04 | -1.15 | -1.70 | -0.00 | -1.81 | -1.15 | -1.70 |
| 2015 | 0.10 | 0.73 | 0.21 | -1.85 | -3.43 | 0.73 | 0.21 |
| 2016 | 0.18 | -0.43 | -0.94 | -0.34 | -1.60 | -0.43 | -0.94 |
| 2017 | 0.26 | 1.33 | 0.84 | 0.21 | -1.32 | 1.33 | 0.84 |
| 2018 | 0.11 | 0.55 | 0.02 | -0.92 | -2.63 | 0.55 | 0.02 |
| 2019 | -0.12 | -0.46 | -0.96 | -0.84 | -2.30 | -0.46 | -0.96 |
| 2020 | 0.45 | 0.40 | 0.20 | 1.02 | 0.37 | 0.40 | 0.20 |
| 2021 | 0.30 | 1.46 | 1.07 | 0.45 | -0.51 | 1.46 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -59% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.76% against 0.65%).
- Against the market: long side 0.72% a year (Sharpe 0.63), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 107%. Raw: long 8.57%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.11% | -0.12 | 0.33 |
| mid | 63% | 0.40% | 0.41 | 0.34 |
| high | 54% | 0.35% | 0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HIBB@2004-01-02 | HIBB | 0.037% | 5.7% | 2517 |
| BNFT@2013-09-18 | BNFT | 0.036% | 5.7% | 1424 |
| PBYI@2012-10-19 | PBYI | -0.035% | -5.4% | 1886 |
| HUBS@2014-10-09 | HUBS | 0.035% | 5.4% | 1495 |
| WFR@2004-01-02 | SUNE | -0.035% | -5.4% | 619 |
| DNLI@2017-12-08 | DNLI | 0.033% | 5.2% | 703 |
| ITMN@2004-01-02 |  | -0.033% | -5.1% | 691 |
| AVII@2004-01-02 | SRPT | -0.032% | -5.0% | 2250 |
| BOOT@2014-10-30 | BOOT | 0.031% | 4.8% | 1337 |
| VSTO@2015-02-10 | VSTO | -0.030% | -4.7% | 1357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00176 | 170.8% | -0.3006% | -4.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2337% | -3.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00275 | 78.6% | -0.2164% | -3.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00226 | 74.6% | -0.1686% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1635% | -2.5% |  |
| 2016-02-24 | BNFT@2013-09-18 | BNFT | 0.00776 | 20.5% | 0.1589% | 2.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00153 | 103.9% | 0.1586% | 2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1370% | -2.1% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00232 | 57.1% | 0.1328% | 2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00098 | 134.8% | -0.1318% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -517% of the gross P&L (16% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.60% against 0.21%).
- Against the market: long side -0.84% a year (Sharpe -0.24), short side 1.03% (Sharpe 0.29; positive = its names lagged the market); long share -426%. Raw: long 7.02%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 236% | 0.50% | 0.19 | 0.33 |
| mid | 20% | 0.04% | 0.02 | 0.34 |
| high | -156% | -0.33% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.314% | -147.6% | 331 |
| WVE@2015-11-11 | WVE | 0.202% | 95.1% | 115 |
| CCXI@2012-02-08 | CCXI | 0.157% | 74.0% | 50 |
| ALNY@2004-05-28 | ALNY | -0.150% | -70.6% | 375 |
| PBYI@2012-10-19 | PBYI | -0.138% | -64.9% | 352 |
| HRTX@2014-01-23 | HRTX | -0.134% | -62.9% | 249 |
| ESPR@2013-06-26 | ESPR | -0.132% | -62.1% | 317 |
| TDSC@2004-01-02 | DDD | 0.130% | 61.2% | 441 |
| RETA@2016-05-26 | RETA | 0.130% | 61.1% | 118 |
| MMR@2004-01-02 | MMR | -0.128% | -60.1% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02056 | 65.4% | -1.3446% | -63.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01347 | 87.0% | -1.1720% | -55.2% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.02367 | -49.5% | 1.1707% | 55.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00735 | 134.8% | -0.9910% | -46.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01333 | 74.1% | -0.9886% | -46.6% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.03209 | -28.7% | -0.9224% | -43.5% |  |
| 2020-06-09 | CLDR@2017-04-28 | CLDR | -0.04101 | 18.7% | -0.7666% | -36.1% |  |
| 2020-04-23 | SCSS@2004-01-02 | SNBR | -0.02632 | 28.9% | -0.7609% | -35.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00815 | 92.7% | -0.7558% | -35.6% |  |
| 2020-01-07 | APA@2004-01-02 | APA | 0.02589 | 26.8% | 0.6938% | 32.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.14 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **37,116**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
