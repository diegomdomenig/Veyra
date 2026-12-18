# r2_sh60_ftd_persistence__spike_z_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control (the doubt test in the z shape): raw = -(fm_42 - median), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -162% / 20% / -52% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.65 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 1.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.14 |
| residual Sharpe after momentum and reversal | 0.52 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.40 |
| rank IC x 100 | -0.22 | 0.31 |
| IC t-stat | -1.65 | 2.94 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.38 |
| Sharpe, gross, best-net half-life | 0.52 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.52** | -0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.28 | 0.20 | 0.02 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.41 | 0.02 | 0.15 | -0.62 | -0.06 | -0.06 | 0.06 | 0.17 | 0.01 | 0.12 | 0.26 | 0.10 | -0.11 | 0.54 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.28 | -0.25% | 0.87% | 6.9% |
| 2 | 0.01 | 0.30 | 0.03% | 0.67% | 5.3% |
| 5 | 0.09 | 0.36 | 0.29% | 0.58% | 4.6% |
| 10 | 0.17 | 0.40 | 0.52% | 0.51% | 4.0% |
| 20 | 0.25 | 0.47 | 0.80% | 0.45% | 3.5% |
| 40 | 0.31 | 0.51 | 0.99% | 0.41% | 3.2% |
| 60 | 0.32 | 0.52 | 1.04% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.21 | -0.21 | -0.21 | -0.21 | -0.20 | -0.19 | -0.18 | -0.16 | -0.15 | -0.15 | -0.16 | -0.16 | -0.17 | -0.17 | -0.17 | -0.18 | -0.17 | -0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.55 | 1.32 | 1.94 | 1.52 | 1.55 | 1.32 |
| 2013 | -0.50 | 0.09 | -0.17 | -0.07 | -0.55 | 0.09 | -0.17 |
| 2014 | -0.30 | 2.91 | 2.65 | 2.96 | 2.47 | 2.91 | 2.65 |
| 2015 | -0.49 | 1.66 | 1.40 | 1.70 | 1.23 | 1.66 | 1.40 |
| 2016 | 0.53 | 2.07 | 1.83 | 0.59 | 0.18 | 2.07 | 1.83 |
| 2017 | -0.27 | 0.01 | -0.24 | -0.06 | -0.48 | 0.01 | -0.24 |
| 2018 | -0.11 | 0.44 | 0.16 | 0.99 | 0.47 | 0.44 | 0.16 |
| 2019 | -0.21 | 0.27 | 0.02 | 0.90 | 0.42 | 0.27 | 0.02 |
| 2020 | -0.51 | -2.21 | -2.40 | -2.65 | -2.96 | -2.21 | -2.40 |
| 2021 | -0.22 | 0.69 | 0.58 | -0.17 | -0.39 | 0.69 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -162% of the gross P&L (20% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.05% against 1.69%).
- Against the market: long side 0.53% a year (Sharpe 0.31), short side 1.15% (Sharpe 0.32; positive = its names lagged the market); long share 31%. Raw: long 8.39%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 2.84% | 0.97 | 0.36 |
| mid | 7% | 0.13% | 0.07 | 0.35 |
| high | -76% | -1.28% | -0.63 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.121% | -7.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.107% | -6.3% | 2328 |
| STRP@2013-08-01 |  | -0.098% | -5.8% | 565 |
| GME@2004-01-02 | GME | -0.084% | -5.0% | 2285 |
| X@2004-01-02 | X | -0.082% | -4.8% | 2517 |
| W@2014-10-02 | W | -0.081% | -4.8% | 1574 |
| KBH@2004-01-02 | KBH | -0.080% | -4.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.076% | -4.5% | 2331 |
| NVAX@2004-01-02 | NVAX | -0.075% | -4.4% | 985 |
| SZI@2004-05-12 | XPO | -0.074% | -4.4% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00305 | 199.7% | -0.6089% | -3.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00463 | 110.5% | -0.5119% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00273 | 171.6% | -0.4683% | -2.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00421 | 86.9% | -0.3658% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00127 | 281.1% | 0.3572% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00208 | 168.1% | -0.3495% | -2.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00383 | 85.8% | -0.3283% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00199 | 151.2% | -0.3016% | -1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00349 | -81.2% | 0.2831% | 1.7% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00208 | 134.8% | -0.2801% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -374% of the gross P&L (21% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.15% against 0.87%).
- Against the market: long side 0.21% a year (Sharpe 0.12), short side 0.62% (Sharpe 0.18; positive = its names lagged the market); long share 25%. Raw: long 8.07%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 2.55% | 0.89 | 0.35 |
| mid | -12% | -0.10% | -0.06 | 0.36 |
| high | -181% | -1.58% | -0.72 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.150% | -17.2% | 2328 |
| GME@2004-01-02 | GME | -0.145% | -16.6% | 2252 |
| STRP@2013-08-01 |  | -0.104% | -11.9% | 565 |
| TSLA@2010-06-29 | TSLA | -0.104% | -11.9% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.097% | -11.1% | 2331 |
| CWEI@2004-01-02 |  | -0.095% | -10.9% | 1340 |
| W@2014-10-02 | W | -0.081% | -9.3% | 1574 |
| NVAX@2004-01-02 | NVAX | -0.080% | -9.2% | 985 |
| CWH@2016-10-07 | CWH | -0.075% | -8.6% | 1070 |
| BLNK@2018-02-14 | BLNK | -0.074% | -8.5% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00279 | 199.7% | -0.5567% | -6.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00148 | 295.4% | 0.4372% | 5.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00434 | 97.6% | -0.4238% | -4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00272 | 151.2% | -0.4108% | -4.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00366 | 108.3% | -0.3960% | -4.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00358 | 110.5% | -0.3956% | -4.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00354 | 95.1% | -0.3363% | -3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00195 | 171.6% | -0.3339% | -3.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00371 | 85.8% | -0.3188% | -3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00333 | -92.8% | 0.3085% | 3.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.05 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **72,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
