# r2_pm10_jump_mom__id

Open-to-close residual jumps only (contrast to __on).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 304% / 15% / 148% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.22 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | -0.0024 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.20 |
| residual Sharpe after momentum and reversal | 0.01 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.17 |
| rank IC x 100 | -0.17 | -0.12 |
| IC t-stat | -2.22 | -1.33 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.63 |
| Sharpe, gross, best-net half-life | 0.15 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.01** | 0.24 | -0.05 | 0.37 |
| unsmoothed (h0) | -0.11 | 0.20 | 0.09 | -0.26 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.14 | 0.17 | 0.00 | -0.02 | -0.01 | 0.56 | 0.10 | 0.10 | 0.14 | -0.22 | -0.26 | -0.30 | -0.13 | 0.11 | 0.42 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.11 | -1.48% | 1.01% | 8.0% |
| 2 | -0.60 | -0.11 | -1.19% | 0.73% | 5.8% |
| 5 | -0.55 | -0.09 | -1.04% | 0.62% | 4.9% |
| 10 | -0.48 | -0.05 | -0.89% | 0.54% | 4.3% |
| 20 | -0.39 | 0.00 | -0.71% | 0.47% | 3.7% |
| 40 | -0.26 | 0.10 | -0.47% | 0.40% | 3.2% |
| 60 | -0.19 | 0.15 | -0.34% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.17 | -0.18 | -0.17 | -0.19 | -0.17 | -0.16 | -0.13 | -0.15 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.16 | -0.16 | -0.15 | -0.12 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.18 | 0.76 | 0.22 | -0.65 | 1.18 | 0.76 |
| 2013 | 0.04 | 1.49 | 1.02 | 1.78 | 0.80 | 1.49 | 1.02 |
| 2014 | -0.11 | 0.16 | -0.21 | 0.25 | -0.39 | 0.16 | -0.21 |
| 2015 | -0.18 | 0.26 | -0.04 | -0.25 | -1.02 | 0.26 | -0.04 |
| 2016 | -0.62 | -1.00 | -1.42 | -0.98 | -1.79 | -1.00 | -1.42 |
| 2017 | -0.19 | -0.05 | -0.45 | 0.42 | -0.37 | -0.05 | -0.45 |
| 2018 | 0.09 | 0.60 | 0.24 | 1.00 | 0.19 | 0.60 | 0.24 |
| 2019 | -0.27 | -0.54 | -0.93 | -0.21 | -1.04 | -0.54 | -0.93 |
| 2020 | -0.15 | -0.36 | -0.60 | -0.65 | -1.01 | -0.36 | -0.60 |
| 2021 | -0.20 | 0.49 | 0.17 | -0.92 | -1.56 | 0.49 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: 304% of the gross P&L (15% of the absolute contributions); top 10 names: 148%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.28%).
- Against the market: long side 0.11% a year (Sharpe 0.10), short side 0.17% (Sharpe 0.15; positive = its names lagged the market); long share 40%. Raw: long 7.95%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.02% | 0.02 | 0.35 |
| mid | 184% | 0.52% | 0.52 | 0.34 |
| high | -90% | -0.25% | -0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.109% | 38.9% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.055% | 19.7% | 336 |
| MAXR@2017-10-10 | MAXR | 0.049% | 17.6% | 756 |
| AVII@2004-01-02 | SRPT | 0.046% | 16.5% | 2328 |
| PRTA@2012-12-21 | PRTA | 0.040% | 14.4% | 1932 |
| CVNA@2017-04-28 | CVNA | 0.040% | 14.2% | 903 |
| BVSN@2004-01-02 | BVSN | 0.038% | 13.6% | 210 |
| INHX@2004-06-04 |  | 0.037% | 13.0% | 40 |
| ICPT@2004-01-02 | ICPT | -0.037% | -13.0% | 2014 |
| SPWRA@2008-09-30 | SPWR | 0.037% | 13.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00250 | 140.1% | 0.3497% | 12.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00391 | 85.8% | 0.3352% | 12.0% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00111 | 281.1% | -0.3126% | -11.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00429 | 68.6% | 0.2946% | 10.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00129 | 199.7% | 0.2568% | 9.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00317 | 76.3% | -0.2421% | -8.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00377 | 61.9% | 0.2332% | 8.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00171 | 134.8% | 0.2307% | 8.2% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00341 | 61.9% | 0.2110% | 7.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00194 | 103.9% | 0.2019% | 7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -381% of the gross P&L (15% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.39% against -0.22%).
- Against the market: long side -0.17% a year (Sharpe -0.16), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 76%. Raw: long 7.67%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.06% | -0.06 | 0.34 |
| mid | -148% | 0.33% | 0.33 | 0.34 |
| high | 220% | -0.49% | -0.53 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.046% | -20.7% | 2285 |
| WTW@2004-01-02 | WW | 0.044% | -19.6% | 2411 |
| CZR@2004-01-06 | CZR | -0.040% | 18.0% | 2162 |
| MRTX@2013-07-15 | MRTX | 0.038% | -16.8% | 1091 |
| PENN@2004-01-02 | PENN | -0.037% | 16.5% | 2517 |
| CD@2004-01-02 | CAR | -0.036% | 16.2% | 2517 |
| MNK@2013-07-01 | MNK | 0.035% | -15.7% | 1302 |
| HAQ.U@2005-07-29 | ALT | -0.035% | 15.6% | 357 |
| MELI@2007-08-10 | MELI | -0.034% | 15.5% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.033% | 14.8% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00171 | 140.1% | 0.2398% | -10.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00268 | 85.8% | 0.2303% | -10.3% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00113 | 188.8% | 0.2138% | -9.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00065 | 281.1% | -0.1823% | 8.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1799% | 8.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00142 | 120.1% | 0.1706% | -7.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00134 | 121.7% | -0.1630% | 7.3% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | 0.00206 | 74.1% | 0.1530% | -6.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00198 | 76.3% | -0.1510% | 6.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00217 | 68.6% | 0.1486% | -6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.09 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
