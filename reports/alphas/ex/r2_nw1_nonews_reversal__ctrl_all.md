# r2_nw1_nonews_reversal__ctrl_all

Control: minus z of t-1 for every name (plain 1-day industry-adjusted reversal, same z).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.33 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.84 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 14% / -0% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -1.65 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 26.6% |
| cost-model cost a year | 9.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / 0.89% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.60 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.36 | 0.11 |
| residual Sharpe after momentum and reversal | 0.33 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.63 |
| rank IC x 100 | -0.04 | 0.02 |
| IC t-stat | -0.28 | 0.11 |
| P&L t-stat, gross, unsmoothed | 1.01 | 0.36 |
| Sharpe, gross, best-net half-life | 0.57 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.79 | **0.33** | -0.12 | 1.01 | 0.84 |
| unsmoothed (h0) | 0.36 | -0.23 | 0.02 | 0.57 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.01 | -0.10 | 0.07 | 0.23 | -0.42 | -0.61 | -0.12 | -0.31 | 0.21 | 0.32 | 0.23 | 0.22 | -0.08 | 0.67 | -1.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.39 | 0.36 | -17.20% | 18.09% | 143.6% |
| 2 | -1.75 | 0.75 | -6.95% | 9.67% | 76.8% |
| 5 | -0.80 | 0.79 | -3.35% | 6.40% | 50.8% |
| 10 | -0.40 | 0.76 | -1.69% | 4.62% | 36.7% |
| 20 | -0.26 | 0.57 | -1.11% | 3.35% | 26.6% |
| 40 | -0.28 | 0.31 | -1.28% | 2.47% | 19.6% |
| 60 | -0.33 | 0.17 | -1.55% | 2.11% | 16.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.02 | 0.16 | -0.19 | -0.13 | 0.02 | -0.03 | 0.01 | -0.21 | -0.11 | 0.09 | 0.09 | 0.14 | -0.14 | -0.10 | 0.03 | 0.06 | -0.01 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.18 | -1.11 | 2.52 | -7.79 | 2.10 | 0.78 |
| 2013 | -0.00 | 0.88 | -2.97 | 0.42 | -12.27 | 0.06 | -1.58 |
| 2014 | -0.60 | -0.60 | -2.84 | -2.54 | -11.50 | -0.76 | -1.76 |
| 2015 | 0.22 | 0.04 | -2.07 | 0.54 | -6.78 | -0.80 | -1.68 |
| 2016 | -0.33 | 0.30 | -2.19 | 0.20 | -7.19 | 1.26 | 0.01 |
| 2017 | -0.00 | 1.02 | -1.92 | 0.21 | -9.32 | 0.61 | -0.70 |
| 2018 | 0.43 | 1.33 | -1.47 | 1.81 | -7.07 | 0.18 | -1.04 |
| 2019 | -0.67 | 0.32 | -2.22 | -1.26 | -9.94 | 1.59 | 0.37 |
| 2020 | 0.33 | 1.85 | 1.15 | 1.23 | -1.41 | 1.06 | 0.67 |
| 2021 | -0.28 | 0.68 | -0.63 | -0.08 | -4.26 | 0.85 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.79

- Top 1% of name-days: 75% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.37% against 3.30%).
- Against the market: long side 1.84% a year (Sharpe 0.80), short side 1.47% (Sharpe 0.72; positive = its names lagged the market); long share 56%. Raw: long 9.71%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.70% | 0.48 | 0.34 |
| mid | 40% | 1.32% | 0.80 | 0.34 |
| high | 39% | 1.29% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.2% | 2055 |
| AMC@2013-12-18 | AMC | -0.040% | -1.2% | 1491 |
| OSTK@2004-01-02 | OSTK | -0.033% | -1.0% | 2181 |
| BTE@2006-03-27 | BTE | -0.031% | -0.9% | 984 |
| PCG@2004-01-02 | PCG | 0.031% | 0.9% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.030% | -0.9% | 545 |
| SIG@2004-11-16 | SIG | 0.030% | 0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.030% | 0.9% | 1491 |
| GME@2004-01-02 | GME | -0.030% | -0.9% | 2285 |
| GCO@2004-01-02 | GCO | 0.030% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00126 | 281.1% | -0.3546% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00314 | 95.2% | -0.2990% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00147 | 171.6% | 0.2527% | 0.8% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00819 | -29.0% | 0.2372% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00108 | 199.7% | -0.2161% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00164 | 112.4% | -0.1846% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00164 | 110.5% | 0.1813% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00226 | -75.9% | 0.1719% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 130.4% | 0.1668% | 0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1519% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -4% of the gross P&L (14% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.11% against 1.14%).
- Against the market: long side 0.44% a year (Sharpe 0.25), short side 0.71% (Sharpe 0.43; positive = its names lagged the market); long share 38%. Raw: long 8.32%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.45% | 0.35 | 0.34 |
| mid | 33% | 0.38% | 0.26 | 0.33 |
| high | 27% | 0.31% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -7.1% | 2285 |
| WATT@2014-03-28 | WATT | 0.043% | 3.7% | 669 |
| ICPT@2012-10-11 | ICPT | -0.036% | -3.1% | 2013 |
| HOLI@2008-08-01 | HOLI | 0.034% | 2.9% | 2390 |
| ACHC@2011-11-01 | ACHC | 0.033% | 2.9% | 2266 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 2.9% | 1087 |
| THC@2004-01-02 | THC | 0.032% | 2.8% | 2472 |
| GCO@2004-01-02 | GCO | 0.032% | 2.8% | 2517 |
| VPRT@2005-09-30 | CMPR | 0.032% | 2.8% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.032% | 2.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2879% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00155 | 168.1% | 0.2598% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00126 | 193.5% | 0.2437% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2268% | -2.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00207 | -87.3% | -0.1811% | -1.6% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1754% | 1.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00320 | 52.9% | 0.1693% | 1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00148 | 103.9% | -0.1542% | -1.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00193 | 73.9% | 0.1425% | 1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00160 | 84.4% | 0.1350% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **14,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
