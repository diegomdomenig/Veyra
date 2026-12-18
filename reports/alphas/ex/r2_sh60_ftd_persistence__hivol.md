# r2_sh60_ftd_persistence__hivol

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; traded among names with above-median 63-session volatility (through t-1) only (catalogue: stronger among volatile names).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 16% / -4% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0059 / -3.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.11 |
| residual Sharpe after momentum and reversal | 0.62 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.43 |
| rank IC x 100 | 0.07 | 0.17 |
| IC t-stat | 0.84 | 2.00 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.31 |
| Sharpe, gross, best-net half-life | 0.57 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.62** | -0.07 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.13 | -0.03 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.36 | -0.04 | 0.17 | -0.61 | -0.11 | -0.04 | -0.02 | 0.13 | 0.10 | 0.16 | 0.26 | 0.09 | -0.19 | 0.49 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.15 | -0.93% | 1.02% | 8.1% |
| 2 | -0.29 | 0.16 | -0.68% | 0.81% | 6.4% |
| 5 | -0.20 | 0.19 | -0.48% | 0.68% | 5.4% |
| 10 | -0.07 | 0.27 | -0.17% | 0.59% | 4.7% |
| 20 | 0.12 | 0.42 | 0.30% | 0.51% | 4.0% |
| 40 | 0.27 | 0.53 | 0.71% | 0.45% | 3.5% |
| 60 | 0.32 | 0.57 | 0.87% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.06 | 0.07 | 0.05 | 0.05 | 0.06 | 0.07 | 0.06 | 0.08 | 0.06 | 0.05 | 0.03 | 0.05 | 0.04 | 0.06 | 0.06 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.08 | 0.80 | 1.52 | 0.96 | 1.08 | 0.80 |
| 2013 | -0.10 | -0.60 | -0.91 | -0.33 | -1.03 | -0.60 | -0.91 |
| 2014 | 0.37 | 2.88 | 2.61 | 3.22 | 2.60 | 2.88 | 2.61 |
| 2015 | 0.04 | 1.80 | 1.48 | 1.23 | 0.55 | 1.80 | 1.48 |
| 2016 | 0.50 | 2.42 | 2.13 | 0.78 | 0.17 | 2.42 | 2.13 |
| 2017 | -0.07 | 0.47 | 0.18 | 0.25 | -0.33 | 0.47 | 0.18 |
| 2018 | -0.02 | -0.45 | -0.74 | 0.09 | -0.54 | -0.45 | -0.74 |
| 2019 | -0.14 | 0.37 | 0.08 | -0.64 | -1.26 | 0.37 | 0.08 |
| 2020 | -0.49 | -2.05 | -2.26 | -2.84 | -3.27 | -2.05 | -2.26 |
| 2021 | 0.42 | 1.30 | 1.13 | 0.19 | -0.22 | 1.30 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -61% of the gross P&L (16% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.42% against 1.54%).
- Against the market: long side 1.15% a year (Sharpe 0.46), short side 0.39% (Sharpe 0.11; positive = its names lagged the market); long share 75%. Raw: long 9.01%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 188% | 2.91% | 1.00 | 0.39 |
| mid | -25% | -0.39% | -0.21 | 0.35 |
| high | -63% | -0.98% | -0.58 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.165% | -10.7% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.085% | 5.5% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.076% | 5.0% | 2014 |
| GPRO@2014-06-26 | GPRO | 0.075% | 4.9% | 1244 |
| SGMS@2004-01-02 | SGMS | 0.068% | 4.4% | 2517 |
| PTC@2004-01-02 | PAR | -0.068% | -4.4% | 442 |
| SEDG@2015-03-26 | SEDG | -0.067% | -4.3% | 1449 |
| SZI@2004-05-12 | XPO | -0.066% | -4.3% | 2370 |
| ESPR@2013-06-26 | ESPR | 0.065% | 4.2% | 1762 |
| LCC@2005-09-27 | AAL | -0.063% | -4.1% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00233 | 281.1% | 0.6543% | 4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00221 | 295.4% | 0.6538% | 4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00278 | 171.6% | -0.4778% | -3.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00294 | 110.5% | -0.3251% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2780% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00165 | 168.1% | -0.2770% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00137 | 193.5% | -0.2650% | -1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00340 | 74.3% | 0.2526% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00146 | 172.2% | 0.2508% | 1.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00317 | 72.5% | -0.2301% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -507% of the gross P&L (11% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.34% against 0.34%).
- Against the market: long side 0.58% a year (Sharpe 0.19), short side -0.25% (Sharpe -0.07; positive = its names lagged the market); long share 174%. Raw: long 8.45%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 654% | 2.22% | 0.94 | 0.37 |
| mid | -246% | -0.83% | -0.54 | 0.36 |
| high | -308% | -1.04% | -0.69 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.116% | -34.2% | 2505 |
| ITCI@2014-01-31 | ITCI | -0.072% | -21.1% | 1533 |
| AVII@2004-01-02 | SRPT | -0.071% | -20.9% | 2185 |
| SPWRA@2008-09-30 | SPWR | -0.068% | -20.2% | 2331 |
| PANL@2004-01-02 | OLED | -0.066% | -19.6% | 2273 |
| W@2014-10-02 | W | -0.060% | -17.8% | 1574 |
| ICPT@2012-10-11 | ICPT | 0.056% | 16.5% | 2014 |
| CWH@2016-10-07 | CWH | -0.055% | -16.3% | 1070 |
| LXU@2004-01-02 | LXU | -0.054% | -16.0% | 1592 |
| MXWL@2004-01-02 | MXWL | 0.053% | 15.6% | 811 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00235 | 295.4% | 0.6949% | 20.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00257 | 193.5% | -0.4972% | -14.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00146 | 281.1% | 0.4111% | 12.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00201 | 171.6% | -0.3445% | -10.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00123 | 230.9% | 0.2834% | 8.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00157 | 172.2% | -0.2698% | -8.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00156 | 170.8% | 0.2668% | 7.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00181 | 130.0% | -0.2357% | -7.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00134 | 168.1% | -0.2245% | -6.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00139 | 151.2% | -0.2107% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.11 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **72,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
