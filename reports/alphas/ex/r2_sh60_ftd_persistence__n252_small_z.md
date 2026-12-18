# r2_sh60_ftd_persistence__n252_small_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 252 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.11 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.15 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 24% / -0% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.19 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.93 |
| Sharpe, net, traded one session later | 0.92 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 3.69% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 3.48% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.85 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.06 | 0.81 |
| residual Sharpe after momentum and reversal | 1.11 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 0.93 |
| rank IC x 100 | -0.02 | 0.28 |
| IC t-stat | -0.19 | 2.17 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.30 |
| Sharpe, gross, best-net half-life | 1.11 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 | 0.74 |
| best-net half-life | 20 | 20 |
| style R² | 0.36 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.11 | **1.11** | -0.04 | 0.02 | 0.00 |
| unsmoothed (h0) | 1.06 | 1.04 | -0.04 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.02 | -0.33 | -0.04 | 0.20 | -0.47 | -0.05 | -0.07 | 0.00 | 0.16 | 0.07 | 0.13 | 0.22 | 0.08 | -0.17 | 0.36 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.75 | 1.06 | 3.23% | 1.09% | 8.7% |
| 2 | 0.78 | 1.03 | 3.32% | 0.84% | 6.6% |
| 5 | 0.84 | 1.06 | 3.48% | 0.67% | 5.4% |
| 10 | 0.89 | 1.09 | 3.61% | 0.55% | 4.4% |
| 20 | 0.93 | 1.11 | 3.69% | 0.47% | 3.7% |
| 40 | 0.92 | 1.09 | 3.57% | 0.43% | 3.4% |
| 60 | 0.92 | 1.09 | 3.55% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.03 | -0.01 | 0.01 | 0.01 | -0.01 | -0.00 | 0.00 | -0.00 | -0.00 | -0.02 | -0.04 | -0.03 | -0.04 | -0.02 | -0.02 | -0.03 | 0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.45 | 2.24 | 2.47 | 2.06 | 2.45 | 2.24 |
| 2013 | 0.10 | 1.19 | 0.99 | 1.44 | 1.07 | 1.19 | 0.99 |
| 2014 | -0.31 | 2.47 | 2.25 | 2.66 | 2.26 | 2.47 | 2.25 |
| 2015 | -0.32 | 2.02 | 1.79 | 1.46 | 1.09 | 2.02 | 1.79 |
| 2016 | 0.94 | 2.47 | 2.26 | 2.39 | 2.04 | 2.47 | 2.26 |
| 2017 | -0.34 | -0.48 | -0.66 | -0.56 | -0.89 | -0.48 | -0.66 |
| 2018 | -0.02 | 1.01 | 0.79 | 1.16 | 0.78 | 1.01 | 0.79 |
| 2019 | -0.16 | 0.84 | 0.62 | 0.52 | 0.19 | 0.84 | 0.62 |
| 2020 | -0.58 | -0.53 | -0.68 | -0.53 | -0.77 | -0.53 | -0.68 |
| 2021 | -0.06 | 1.28 | 1.16 | 1.26 | 1.07 | 1.28 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.11

- Top 1% of name-days: -4% of the gross P&L (24% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 4.36% against 4.40%).
- Against the market: long side 0.92% a year (Sharpe 0.35), short side 3.48% (Sharpe 0.85; positive = its names lagged the market); long share 21%. Raw: long 8.79%, short -4.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 4.29% | 1.04 | 0.64 |
| mid | 1% | 0.03% | 0.01 | 0.35 |
| high | 2% | 0.08% | 0.35 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.257% | -5.8% | 564 |
| KERX@2004-01-02 | KERX | 0.167% | 3.8% | 924 |
| EDMC@2009-10-02 | EDMC | 0.161% | 3.7% | 147 |
| ESPR@2013-06-26 | ESPR | 0.147% | 3.3% | 1761 |
| EOLS@2018-02-08 | EOLS | 0.146% | 3.3% | 273 |
| CWH@2016-10-07 | CWH | -0.130% | -3.0% | 1069 |
| CVM@2004-01-02 | CVM | -0.130% | -2.9% | 587 |
| ZYNE@2015-08-05 | ZYNE | 0.127% | 2.9% | 630 |
| EBIX@2004-01-02 | EBIX | -0.127% | -2.9% | 2396 |
| UBNT@2011-10-14 | UI | -0.123% | -2.8% | 2306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00761 | 168.1% | -1.2787% | -2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00621 | 151.2% | -0.9384% | -2.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01001 | 72.5% | -0.7259% | -1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00794 | -81.2% | 0.6447% | 1.5% | yes |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00671 | 76.3% | -0.5125% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00289 | 171.6% | -0.4962% | -1.1% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00827 | 53.7% | -0.4444% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00391 | 112.4% | -0.4399% | -1.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00851 | 51.7% | -0.4397% | -1.0% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | -0.00923 | -46.6% | 0.4299% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.06

- Top 1% of name-days: -33% of the gross P&L (23% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 4.77% against 4.57%).
- Against the market: long side 0.97% a year (Sharpe 0.35), short side 3.59% (Sharpe 0.80; positive = its names lagged the market); long share 21%. Raw: long 8.84%, short -4.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 4.36% | 1.02 | 0.65 |
| mid | 3% | 0.15% | 0.05 | 0.35 |
| high | 2% | 0.07% | 0.50 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.196% | -4.3% | 495 |
| ITCI@2014-01-31 | ITCI | -0.184% | -4.0% | 1410 |
| KERX@2004-01-02 | KERX | 0.165% | 3.6% | 695 |
| USNA@2004-01-02 | USNA | -0.152% | -3.3% | 2416 |
| ZYNE@2015-08-05 | ZYNE | 0.144% | 3.1% | 621 |
| EOLS@2018-02-08 | EOLS | 0.143% | 3.1% | 273 |
| EDMC@2009-10-02 | EDMC | 0.141% | 3.1% | 147 |
| CVM@2004-01-02 | CVM | -0.132% | -2.9% | 587 |
| GTT@2013-06-17 | GTT | 0.129% | 2.8% | 818 |
| EBIX@2004-01-02 | EBIX | -0.126% | -2.8% | 2396 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00969 | 193.5% | -1.8755% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00776 | 172.2% | -1.3371% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00714 | 168.1% | -1.2007% | -2.6% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01563 | 51.7% | -0.8077% | -1.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00924 | -78.8% | 0.7282% | 1.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00944 | 72.5% | -0.6848% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00801 | -81.2% | 0.6499% | 1.4% | yes |
| 2012-02-16 | ITRI@2004-01-02 | ITRI | -0.03087 | 20.2% | -0.6250% | -1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00710 | -87.3% | 0.6204% | 1.4% | yes |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00947 | -59.5% | 0.5637% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.13 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **72,893**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
