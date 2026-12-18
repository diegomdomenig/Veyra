# r2_sh60_ftd_persistence__tail25_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; tail book: raw = -fd_42 where fd_42 >= 0.25, else 0; z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.98 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 36% / -51% |
| rank IC (1 session ahead), mean | -0.0064 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.55 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0174 / -4.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 3.22% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 3.90% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.58 | 0.49 |
| residual Sharpe after momentum and reversal | 0.67 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.75 |
| rank IC x 100 | -0.64 | 0.06 |
| IC t-stat | -2.55 | 0.34 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.36 |
| Sharpe, gross, best-net half-life | 0.76 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.67** | 0.13 | 0.09 | 0.02 |
| unsmoothed (h0) | 0.58 | 0.44 | 0.16 | 0.20 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.28 | 0.07 | 0.11 | -0.39 | 0.07 | -0.10 | 0.17 | 0.15 | -0.10 | -0.01 | 0.13 | 0.00 | 0.05 | 0.31 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.58 | 2.22% | 0.93% | 7.4% |
| 2 | 0.42 | 0.59 | 2.46% | 0.74% | 5.9% |
| 5 | 0.49 | 0.65 | 2.82% | 0.65% | 5.2% |
| 10 | 0.53 | 0.67 | 2.93% | 0.58% | 4.6% |
| 20 | 0.57 | 0.71 | 3.07% | 0.51% | 4.1% |
| 40 | 0.59 | 0.73 | 3.11% | 0.48% | 3.8% |
| 60 | 0.62 | 0.76 | 3.22% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.64 | -0.64 | -0.66 | -0.63 | -0.63 | -0.63 | -0.63 | -0.63 | -0.62 | -0.64 | -0.63 | -0.64 | -0.66 | -0.66 | -0.65 | -0.66 | -0.65 | -0.68 | -0.69 | -0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.14 | 0.66 | 0.51 | 0.56 | 0.33 | 0.66 | 0.51 |
| 2013 | -0.74 | 0.97 | 0.79 | 1.08 | 0.83 | 0.97 | 0.79 |
| 2014 | -0.84 | 3.77 | 3.58 | 3.51 | 3.25 | 3.77 | 3.58 |
| 2015 | -1.53 | 1.11 | 0.93 | 0.78 | 0.52 | 1.11 | 0.93 |
| 2016 | 0.03 | 1.29 | 1.10 | -0.14 | -0.36 | 1.29 | 1.10 |
| 2017 | -0.50 | -0.05 | -0.20 | -1.11 | -1.29 | -0.05 | -0.20 |
| 2018 | 0.15 | 2.34 | 2.19 | 2.15 | 1.93 | 2.34 | 2.19 |
| 2019 | -0.29 | 0.92 | 0.78 | 1.11 | 0.90 | 0.92 | 0.78 |
| 2020 | 0.02 | -0.78 | -0.92 | -0.23 | -0.43 | -0.78 | -0.92 |
| 2021 | -1.53 | 0.02 | -0.07 | 0.01 | -0.13 | 0.02 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: -27% of the gross P&L (36% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 4.72% against 3.93%).
- Against the market: long side 0.05% a year (Sharpe 0.02), short side 3.90% (Sharpe 0.64; positive = its names lagged the market); long share 1%. Raw: long 7.90%, short -3.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 3.07% | 0.97 | 0.35 |
| mid | 54% | 2.11% | 0.77 | 0.36 |
| high | -32% | -1.25% | -0.40 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.333% | -8.5% | 2285 |
| STRP@2013-08-01 |  | -0.317% | -8.1% | 565 |
| NVAX@2004-01-02 | NVAX | -0.293% | -7.4% | 985 |
| AVII@2004-01-02 | SRPT | -0.251% | -6.4% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.235% | -6.0% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.221% | -5.6% | 336 |
| CVM@2004-01-02 | CVM | -0.212% | -5.4% | 588 |
| MJES@2005-01-26 | PTE | 0.208% | 5.3% | 272 |
| X@2004-01-02 | X | -0.178% | -4.5% | 2517 |
| RAD@2004-01-02 | RAD | -0.177% | -4.5% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00975 | 199.7% | -1.9468% | -5.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.01322 | 86.9% | -1.1480% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00664 | 168.1% | -1.1168% | -2.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00636 | 151.2% | -0.9623% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00663 | 134.8% | -0.8937% | -2.3% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.01567 | 56.7% | -0.8894% | -2.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01385 | -62.9% | 0.8713% | 2.2% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.01537 | 55.9% | -0.8588% | -2.2% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.02190 | 38.6% | -0.8444% | -2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00918 | -81.2% | 0.7448% | 1.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -57% of the gross P&L (43% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 4.24% against 3.40%).
- Against the market: long side 0.19% a year (Sharpe 0.06), short side 3.21% (Sharpe 0.47; positive = its names lagged the market); long share 6%. Raw: long 8.04%, short -4.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 2.62% | 0.74 | 0.33 |
| mid | 46% | 1.58% | 0.47 | 0.36 |
| high | -23% | -0.79% | -0.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.342% | -10.0% | 565 |
| SOLR@2008-07-24 |  | 0.304% | 8.9% | 506 |
| RAD@2004-01-02 | RAD | -0.291% | -8.6% | 1488 |
| NVAX@2004-01-02 | NVAX | -0.281% | -8.2% | 985 |
| TDSC@2004-01-02 | DDD | -0.277% | -8.1% | 2434 |
| RH@2012-11-02 | RH | -0.269% | -7.9% | 2055 |
| OSTK@2004-01-02 | OSTK | 0.252% | 7.4% | 2181 |
| JWN@2004-01-02 | JWN | -0.243% | -7.1% | 2517 |
| CWEI@2004-01-02 |  | -0.231% | -6.8% | 1340 |
| SPWRA@2008-09-30 | SPWR | -0.228% | -6.7% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01727 | 151.2% | -2.6113% | -7.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01032 | 199.7% | -2.0606% | -6.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.02332 | -62.9% | 1.4674% | 4.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01411 | -92.8% | 1.3084% | 3.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00723 | 168.1% | -1.2155% | -3.6% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.02959 | 40.0% | -1.1831% | -3.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01004 | 114.4% | -1.1476% | -3.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.01250 | 86.9% | -1.0861% | -3.2% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.01779 | 59.0% | -1.0490% | -3.1% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.01732 | -57.4% | 0.9937% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | -0.44 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **72,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
