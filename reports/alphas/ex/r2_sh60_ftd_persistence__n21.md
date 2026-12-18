# r2_sh60_ftd_persistence__n21

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 21 settlement dates (catalogue variant).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 16% / -21% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.78 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | -0.0112 / -4.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.87% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.07 |
| residual Sharpe after momentum and reversal | 0.61 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.35 |
| rank IC x 100 | -0.22 | 0.09 |
| IC t-stat | -1.78 | 0.94 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.19 |
| Sharpe, gross, best-net half-life | 0.57 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.61** | -0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.16 | 0.09 | -0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.03 | -0.41 | -0.02 | 0.19 | -0.67 | -0.08 | -0.04 | 0.01 | 0.13 | 0.07 | 0.14 | 0.26 | 0.09 | -0.17 | 0.58 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.16 | -0.93% | 0.99% | 7.9% |
| 2 | -0.29 | 0.28 | -0.58% | 0.90% | 7.1% |
| 5 | -0.16 | 0.33 | -0.33% | 0.78% | 6.2% |
| 10 | -0.05 | 0.36 | -0.12% | 0.66% | 5.3% |
| 20 | 0.10 | 0.44 | 0.24% | 0.54% | 4.3% |
| 40 | 0.26 | 0.53 | 0.67% | 0.45% | 3.6% |
| 60 | 0.32 | 0.57 | 0.86% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.20 | -0.20 | -0.21 | -0.20 | -0.18 | -0.18 | -0.18 | -0.19 | -0.21 | -0.22 | -0.24 | -0.23 | -0.23 | -0.24 | -0.24 | -0.23 | -0.26 | -0.28 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.39 | 1.10 | 1.96 | 1.25 | 1.39 | 1.10 |
| 2013 | -0.42 | -0.18 | -0.52 | -0.00 | -0.84 | -0.18 | -0.52 |
| 2014 | -0.09 | 2.96 | 2.64 | 2.39 | 1.55 | 2.96 | 2.64 |
| 2015 | -0.65 | 2.16 | 1.81 | 1.23 | 0.39 | 2.16 | 1.81 |
| 2016 | 0.25 | 2.21 | 1.91 | 0.89 | 0.16 | 2.21 | 1.91 |
| 2017 | -0.31 | 0.39 | 0.09 | 0.03 | -0.66 | 0.39 | 0.09 |
| 2018 | -0.16 | -0.10 | -0.43 | 0.71 | -0.13 | -0.10 | -0.43 |
| 2019 | -0.19 | 1.01 | 0.68 | 0.26 | -0.51 | 1.01 | 0.68 |
| 2020 | -0.34 | -2.33 | -2.54 | -2.49 | -2.96 | -2.33 | -2.54 |
| 2021 | -0.28 | 0.91 | 0.76 | -0.31 | -0.75 | 0.91 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -95% of the gross P&L (16% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.57% against 1.53%).
- Against the market: long side 0.64% a year (Sharpe 0.48), short side 0.87% (Sharpe 0.33; positive = its names lagged the market); long share 42%. Raw: long 8.51%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 183% | 2.79% | 0.97 | 0.35 |
| mid | -10% | -0.16% | -0.10 | 0.34 |
| high | -72% | -1.11% | -0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.132% | -8.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.073% | -4.8% | 2328 |
| W@2014-10-02 | W | -0.060% | -3.9% | 1574 |
| ESPR@2013-06-26 | ESPR | 0.057% | 3.7% | 1762 |
| STRP@2013-08-01 |  | -0.057% | -3.7% | 565 |
| SZI@2004-05-12 | XPO | -0.057% | -3.7% | 2370 |
| SPWRA@2008-09-30 | SPWR | -0.056% | -3.7% | 2331 |
| ICPT@2012-10-11 | ICPT | 0.056% | 3.7% | 2014 |
| X@2004-01-02 | X | -0.055% | -3.6% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.055% | 3.6% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00162 | 281.1% | 0.4561% | 3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00141 | 295.4% | 0.4176% | 2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00233 | 171.6% | -0.4004% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00268 | 110.5% | -0.2962% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00146 | 193.5% | -0.2818% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00146 | 168.1% | -0.2458% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00105 | 199.7% | -0.2103% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00136 | 151.2% | -0.2063% | -1.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00277 | 72.5% | -0.2007% | -1.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00238 | 82.2% | -0.1958% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -624% of the gross P&L (14% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.34% against 0.31%).
- Against the market: long side 0.13% a year (Sharpe 0.09), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share 46%. Raw: long 7.99%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 589% | 1.85% | 0.92 | 0.33 |
| mid | -156% | -0.49% | -0.41 | 0.36 |
| high | -333% | -1.05% | -0.78 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.080% | -25.4% | 2318 |
| TSLA@2010-06-29 | TSLA | -0.059% | -18.8% | 2507 |
| MRNA@2018-12-07 | MRNA | -0.049% | -15.5% | 519 |
| STRP@2013-08-01 |  | -0.044% | -13.9% | 565 |
| CVNA@2017-04-28 | CVNA | -0.043% | -13.8% | 893 |
| CEVA@2004-01-02 | CEVA | 0.040% | 12.6% | 2507 |
| DDS@2004-01-02 | DDS | -0.038% | -12.1% | 2507 |
| GTT@2013-06-17 | GTT | 0.037% | 11.8% | 809 |
| SOLR@2008-07-24 |  | 0.037% | 11.6% | 506 |
| LNG@2004-01-02 | LNG | -0.035% | -11.0% | 2507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00199 | 193.5% | -0.3858% | -12.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00189 | 171.6% | -0.3242% | -10.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00105 | 295.4% | 0.3110% | 9.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00132 | 172.2% | -0.2282% | -7.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00079 | 281.1% | 0.2218% | 7.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00130 | 151.2% | -0.1971% | -6.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1783% | -5.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00164 | 97.6% | -0.1605% | -5.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00143 | 110.5% | -0.1578% | -5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1396% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.09 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **71,129**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
