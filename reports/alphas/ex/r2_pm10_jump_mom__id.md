# r2_pm10_jump_mom__id

Open-to-close residual jumps only (contrast to __on).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 377% / 14% / 179% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.24 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | -0.0025 / -2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.22 |
| residual Sharpe after momentum and reversal | -0.01 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.19 |
| rank IC x 100 | -0.17 | -0.12 |
| IC t-stat | -2.24 | -1.26 |
| P&L t-stat, gross, unsmoothed | -0.41 | -0.70 |
| Sharpe, gross, best-net half-life | 0.13 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **-0.01** | 0.23 | -0.05 | 0.36 |
| unsmoothed (h0) | -0.15 | 0.17 | 0.09 | -0.26 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.13 | 0.18 | 0.01 | -0.04 | -0.03 | 0.55 | 0.11 | 0.09 | 0.15 | -0.24 | -0.26 | -0.29 | -0.27 | 0.07 | 0.42 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.15 | -1.56% | 1.01% | 8.0% |
| 2 | -0.65 | -0.15 | -1.28% | 0.73% | 5.8% |
| 5 | -0.60 | -0.14 | -1.14% | 0.62% | 4.9% |
| 10 | -0.54 | -0.11 | -0.99% | 0.54% | 4.3% |
| 20 | -0.45 | -0.05 | -0.80% | 0.47% | 3.7% |
| 40 | -0.31 | 0.06 | -0.55% | 0.40% | 3.2% |
| 60 | -0.22 | 0.13 | -0.39% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.17 | -0.18 | -0.18 | -0.19 | -0.17 | -0.16 | -0.13 | -0.15 | -0.13 | -0.14 | -0.15 | -0.14 | -0.16 | -0.17 | -0.16 | -0.15 | -0.13 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.18 | 0.77 | 0.16 | -0.69 | 1.18 | 0.77 |
| 2013 | 0.05 | 1.53 | 1.06 | 1.80 | 0.81 | 1.53 | 1.06 |
| 2014 | -0.12 | 0.09 | -0.28 | 0.27 | -0.38 | 0.09 | -0.28 |
| 2015 | -0.15 | 0.35 | 0.05 | -0.07 | -0.84 | 0.35 | 0.05 |
| 2016 | -0.63 | -0.85 | -1.28 | -1.05 | -1.87 | -0.85 | -1.28 |
| 2017 | -0.18 | -0.17 | -0.55 | 0.42 | -0.36 | -0.17 | -0.55 |
| 2018 | 0.11 | 0.61 | 0.24 | 0.96 | 0.13 | 0.61 | 0.24 |
| 2019 | -0.30 | -0.68 | -1.07 | -0.52 | -1.36 | -0.68 | -1.07 |
| 2020 | -0.19 | -0.51 | -0.77 | -0.79 | -1.16 | -0.51 | -0.77 |
| 2021 | -0.17 | 0.44 | 0.13 | -0.89 | -1.52 | 0.44 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: 377% of the gross P&L (14% of the absolute contributions); top 10 names: 179%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.23%).
- Against the market: long side 0.12% a year (Sharpe 0.10), short side 0.12% (Sharpe 0.11; positive = its names lagged the market); long share 50%. Raw: long 7.98%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.11% | 0.12 | 0.35 |
| mid | 142% | 0.33% | 0.33 | 0.34 |
| high | -90% | -0.21% | -0.23 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.105% | 45.4% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.055% | 23.7% | 336 |
| MAXR@2017-10-10 | MAXR | 0.051% | 22.0% | 756 |
| AVII@2004-01-02 | SRPT | 0.047% | 20.4% | 2328 |
| CVNA@2017-04-28 | CVNA | 0.041% | 17.5% | 903 |
| PRTA@2012-12-21 | PRTA | 0.040% | 17.2% | 1911 |
| BVSN@2004-01-02 | BVSN | 0.039% | 16.7% | 231 |
| INHX@2004-06-04 |  | 0.037% | 15.9% | 40 |
| ENPH@2012-03-30 | ENPH | -0.036% | -15.7% | 989 |
| SPWRA@2008-09-30 | SPWR | 0.036% | 15.5% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00251 | 140.1% | 0.3518% | 15.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00387 | 85.8% | 0.3321% | 14.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3031% | -13.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00429 | 68.6% | 0.2944% | 12.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00133 | 199.7% | 0.2652% | 11.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00313 | 76.3% | -0.2393% | -10.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00378 | 61.9% | 0.2341% | 10.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00166 | 134.8% | 0.2233% | 9.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00343 | 61.9% | 0.2125% | 9.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00273 | -74.4% | -0.2030% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -271% of the gross P&L (15% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.46% against -0.31%).
- Against the market: long side -0.16% a year (Sharpe -0.15), short side -0.16% (Sharpe -0.11; positive = its names lagged the market); long share 51%. Raw: long 7.71%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | -0.06% | -0.06 | 0.34 |
| mid | -87% | 0.27% | 0.26 | 0.34 |
| high | 168% | -0.52% | -0.56 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | 0.043% | -14.0% | 2411 |
| GME@2004-01-02 | GME | 0.043% | -14.0% | 2285 |
| CD@2004-01-02 | CAR | -0.042% | 13.6% | 2517 |
| MRTX@2013-07-15 | MRTX | 0.037% | -12.0% | 1112 |
| PENN@2004-01-02 | PENN | -0.037% | 12.0% | 2517 |
| MNK@2013-07-01 | MNK | 0.035% | -11.2% | 1302 |
| MELI@2007-08-10 | MELI | -0.034% | 11.1% | 2517 |
| APA@2004-01-02 | APA | -0.034% | 11.1% | 2496 |
| ENPH@2012-03-30 | ENPH | -0.033% | 10.8% | 989 |
| PTCT@2013-06-20 | PTCT | -0.032% | 10.5% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00170 | 140.1% | 0.2376% | -7.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00267 | 85.8% | 0.2287% | -7.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1775% | 5.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00102 | 170.8% | -0.1742% | 5.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00141 | 120.1% | 0.1696% | -5.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00134 | 121.7% | -0.1636% | 5.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00215 | 74.1% | 0.1594% | -5.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00193 | 76.3% | -0.1473% | 4.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00214 | 68.6% | 0.1466% | -4.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00073 | 199.7% | 0.1460% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.10 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **6,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
