# r2_sh60_ftd_persistence__n63_small_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 63 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.09 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.14 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 24% / 5% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.91 |
| Sharpe, net, traded one session later | 0.92 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 3.49% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 3.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.85 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.92 | 0.76 |
| residual Sharpe after momentum and reversal | 1.09 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.94 |
| rank IC x 100 | -0.10 | 0.18 |
| IC t-stat | -0.84 | 1.40 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.15 |
| Sharpe, gross, best-net half-life | 1.09 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.91 | 0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.09 | **1.09** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.88 | -0.03 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.01 | -0.31 | -0.03 | 0.21 | -0.47 | -0.04 | -0.07 | 0.02 | 0.13 | 0.04 | 0.12 | 0.21 | 0.06 | -0.13 | 0.35 | 0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.92 | 2.38% | 1.18% | 9.4% |
| 2 | 0.63 | 0.91 | 2.55% | 0.90% | 7.2% |
| 5 | 0.71 | 0.96 | 2.81% | 0.73% | 5.8% |
| 10 | 0.80 | 1.02 | 3.11% | 0.60% | 4.7% |
| 20 | 0.89 | 1.09 | 3.42% | 0.50% | 4.0% |
| 40 | 0.90 | 1.09 | 3.46% | 0.45% | 3.6% |
| 60 | 0.91 | 1.09 | 3.49% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.11 | -0.09 | -0.08 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.07 | -0.07 | -0.09 | -0.11 | -0.12 | -0.10 | -0.09 | -0.12 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 3.11 | 2.91 | 3.21 | 2.78 | 3.11 | 2.91 |
| 2013 | -0.00 | 1.11 | 0.91 | 2.04 | 1.64 | 1.11 | 0.91 |
| 2014 | -0.33 | 2.13 | 1.92 | 2.50 | 2.07 | 2.13 | 1.92 |
| 2015 | -0.28 | 1.67 | 1.45 | 1.00 | 0.61 | 1.67 | 1.45 |
| 2016 | 0.94 | 2.28 | 2.07 | 1.67 | 1.28 | 2.28 | 2.07 |
| 2017 | -0.32 | -0.64 | -0.83 | -1.27 | -1.62 | -0.64 | -0.83 |
| 2018 | 0.01 | 1.38 | 1.17 | 1.11 | 0.69 | 1.38 | 1.17 |
| 2019 | -0.15 | 0.68 | 0.48 | 0.98 | 0.62 | 0.68 | 0.48 |
| 2020 | -0.60 | -0.78 | -0.95 | -1.25 | -1.53 | -0.78 | -0.95 |
| 2021 | -0.31 | 1.32 | 1.20 | 1.15 | 0.91 | 1.32 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.09

- Top 1% of name-days: 0% of the gross P&L (24% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 4.14% against 4.18%).
- Against the market: long side 0.86% a year (Sharpe 0.33), short side 3.31% (Sharpe 0.83; positive = its names lagged the market); long share 21%. Raw: long 8.73%, short -4.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 4.29% | 1.06 | 0.64 |
| mid | -5% | -0.22% | -0.07 | 0.35 |
| high | 3% | 0.11% | 0.30 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.220% | -5.3% | 564 |
| CVM@2004-01-02 | CVM | -0.160% | -3.8% | 587 |
| KERX@2004-01-02 | KERX | 0.156% | 3.7% | 927 |
| EOLS@2018-02-08 | EOLS | 0.148% | 3.5% | 273 |
| ESPR@2013-06-26 | ESPR | 0.135% | 3.2% | 1761 |
| ZYNE@2015-08-05 | ZYNE | 0.126% | 3.0% | 630 |
| GTT@2013-06-17 | GTT | 0.126% | 3.0% | 818 |
| MJES@2005-01-26 | PTE | 0.126% | 3.0% | 271 |
| EBIX@2004-01-02 | EBIX | -0.125% | -3.0% | 2517 |
| CYRX@2015-07-24 | CYRX | -0.121% | -2.9% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00685 | 168.1% | -1.1521% | -2.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01263 | 72.5% | -0.9161% | -2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00928 | -81.2% | 0.7530% | 1.8% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00434 | 151.2% | -0.6565% | -1.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00839 | 76.3% | -0.6403% | -1.5% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01088 | 52.4% | -0.5697% | -1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00869 | -62.9% | 0.5465% | 1.3% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.00879 | 58.4% | -0.5133% | -1.2% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.01051 | 48.2% | -0.5060% | -1.2% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01064 | 47.2% | -0.5025% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: -44% of the gross P&L (24% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.99% against 3.81%).
- Against the market: long side 0.65% a year (Sharpe 0.23), short side 3.14% (Sharpe 0.72; positive = its names lagged the market); long share 17%. Raw: long 8.53%, short -4.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 3.83% | 0.92 | 0.65 |
| mid | -3% | -0.12% | -0.04 | 0.35 |
| high | 2% | 0.09% | 0.53 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.188% | -5.0% | 1410 |
| STRP@2013-08-01 |  | -0.188% | -4.9% | 495 |
| CWEI@2004-01-02 |  | -0.173% | -4.5% | 1197 |
| KERX@2004-01-02 | KERX | 0.166% | 4.4% | 695 |
| CVM@2004-01-02 | CVM | -0.155% | -4.1% | 587 |
| ZGNX@2010-11-23 | ZGNX | -0.149% | -3.9% | 1335 |
| NVTL@2004-01-02 | INSG | -0.142% | -3.7% | 286 |
| USNA@2004-01-02 | USNA | -0.139% | -3.7% | 2517 |
| CWH@2016-10-07 | CWH | -0.123% | -3.2% | 641 |
| MJES@2005-01-26 | PTE | 0.116% | 3.0% | 271 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01000 | 193.5% | -1.9345% | -5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00851 | 172.2% | -1.4654% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00667 | 168.1% | -1.1207% | -2.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01216 | 72.5% | -0.8818% | -2.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00976 | -78.8% | 0.7694% | 2.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00902 | -81.2% | 0.7319% | 1.9% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.01076 | 61.6% | -0.6629% | -1.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01093 | -59.5% | 0.6503% | 1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00740 | -87.3% | 0.6467% | 1.7% | yes |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00993 | -62.9% | 0.6249% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.09 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **73,047**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
