# r2_sh60_ftd_persistence__n252_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 252 dates, z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 23% / -46% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 31% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 1.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.36 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.58 | 0.33 |
| residual Sharpe after momentum and reversal | 0.65 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.50 |
| rank IC x 100 | -0.15 | 0.47 |
| IC t-stat | -0.97 | 4.00 |
| P&L t-stat, gross, unsmoothed | 1.66 | 0.92 |
| Sharpe, gross, best-net half-life | 0.64 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.26 |
| best-net half-life | 60 | 20 |
| style R² | 0.50 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.65** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.54 | -0.01 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.01 | -0.40 | 0.04 | 0.14 | -0.58 | -0.07 | -0.07 | 0.07 | 0.18 | 0.02 | 0.10 | 0.25 | 0.09 | -0.12 | 0.50 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.58 | 0.97% | 1.00% | 7.9% |
| 2 | 0.34 | 0.61 | 1.30% | 0.78% | 6.2% |
| 5 | 0.38 | 0.61 | 1.41% | 0.64% | 5.0% |
| 10 | 0.40 | 0.61 | 1.49% | 0.52% | 4.1% |
| 20 | 0.44 | 0.63 | 1.60% | 0.44% | 3.5% |
| 40 | 0.46 | 0.64 | 1.65% | 0.41% | 3.2% |
| 60 | 0.46 | 0.64 | 1.65% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.14 | -0.16 | -0.16 | -0.13 | -0.13 | -0.16 | -0.16 | -0.16 | -0.16 | -0.17 | -0.19 | -0.19 | -0.18 | -0.20 | -0.20 | -0.20 | -0.19 | -0.18 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 1.44 | 1.20 | 1.69 | 1.26 | 1.44 | 1.20 |
| 2013 | -0.38 | 0.13 | -0.11 | 0.49 | 0.07 | 0.13 | -0.11 |
| 2014 | -0.20 | 3.02 | 2.79 | 3.34 | 2.86 | 3.02 | 2.79 |
| 2015 | -0.72 | 2.05 | 1.81 | 1.96 | 1.51 | 2.05 | 1.81 |
| 2016 | 0.82 | 2.28 | 2.05 | 1.99 | 1.56 | 2.28 | 2.05 |
| 2017 | -0.11 | 0.11 | -0.11 | -0.18 | -0.60 | 0.11 | -0.11 |
| 2018 | -0.32 | 0.52 | 0.28 | 0.54 | 0.08 | 0.52 | 0.28 |
| 2019 | -0.05 | 0.65 | 0.41 | 0.64 | 0.23 | 0.65 | 0.41 |
| 2020 | -0.53 | -1.47 | -1.64 | -1.55 | -1.82 | -1.47 | -1.64 |
| 2021 | 0.03 | 0.45 | 0.35 | 0.27 | 0.10 | 0.45 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -95% of the gross P&L (23% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.52% against 2.30%).
- Against the market: long side 0.55% a year (Sharpe 0.29), short side 1.75% (Sharpe 0.44; positive = its names lagged the market); long share 24%. Raw: long 8.41%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 3.00% | 1.06 | 0.36 |
| mid | 21% | 0.48% | 0.29 | 0.35 |
| high | -51% | -1.18% | -0.53 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.227% | -9.9% | 2406 |
| STRP@2013-08-01 |  | -0.172% | -7.5% | 565 |
| AVII@2004-01-02 | SRPT | -0.139% | -6.0% | 2328 |
| NVAX@2004-01-02 | NVAX | -0.136% | -5.9% | 985 |
| X@2004-01-02 | X | -0.124% | -5.4% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.117% | 5.1% | 1244 |
| Z@2011-07-20 | Z | -0.102% | -4.5% | 2391 |
| RH@2012-11-02 | RH | -0.093% | -4.0% | 2055 |
| DDS@2004-01-02 | DDS | -0.090% | -3.9% | 2517 |
| CWH@2016-10-07 | CWH | -0.087% | -3.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00399 | 199.7% | -0.7976% | -3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00471 | 168.1% | -0.7921% | -3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00416 | 151.2% | -0.6296% | -2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00130 | 281.1% | 0.3652% | 1.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00486 | 72.5% | -0.3525% | -1.5% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00674 | 51.7% | -0.3481% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00419 | -81.2% | 0.3399% | 1.5% | yes |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00598 | 56.7% | -0.3392% | -1.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00583 | 55.9% | -0.3258% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2921% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -152% of the gross P&L (25% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.64% against 2.22%).
- Against the market: long side 0.57% a year (Sharpe 0.31), short side 1.62% (Sharpe 0.39; positive = its names lagged the market); long share 26%. Raw: long 8.43%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 2.97% | 1.02 | 0.35 |
| mid | 25% | 0.55% | 0.32 | 0.35 |
| high | -59% | -1.30% | -0.54 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.217% | -9.8% | 2406 |
| NVAX@2004-01-02 | NVAX | -0.159% | -7.2% | 985 |
| AVII@2004-01-02 | SRPT | -0.135% | -6.1% | 2328 |
| STRP@2013-08-01 |  | -0.123% | -5.6% | 565 |
| ITCI@2014-01-31 | ITCI | -0.107% | -4.8% | 1595 |
| GPRO@2014-06-26 | GPRO | 0.096% | 4.3% | 1244 |
| LCC@2005-09-27 | AAL | -0.088% | -4.0% | 2516 |
| BLNK@2018-02-14 | BLNK | -0.082% | -3.7% | 336 |
| KERX@2004-01-02 | KERX | 0.080% | 3.6% | 991 |
| RH@2012-11-02 | RH | -0.080% | -3.6% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00525 | 193.5% | -1.0152% | -4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00394 | 199.7% | -0.7876% | -3.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00794 | 97.6% | -0.7753% | -3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00437 | 172.2% | -0.7532% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00380 | 168.1% | -0.6395% | -2.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00694 | 51.7% | -0.3585% | -1.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00455 | -78.8% | 0.3582% | 1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00401 | -87.3% | 0.3505% | 1.6% | yes |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00467 | 72.5% | -0.3386% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00218 | 151.2% | -0.3291% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.04 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **72,823**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
