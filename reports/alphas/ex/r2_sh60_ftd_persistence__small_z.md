# r2_sh60_ftd_persistence__small_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.02 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.09 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 24% / 4% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.85 |
| Sharpe, net, traded one session later | 0.86 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 3.26% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 3.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.81 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.85 | 0.71 |
| residual Sharpe after momentum and reversal | 1.02 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.90 |
| rank IC x 100 | -0.13 | 0.15 |
| IC t-stat | -1.11 | 1.11 |
| P&L t-stat, gross, unsmoothed | 2.49 | 2.01 |
| Sharpe, gross, best-net half-life | 1.04 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 | 0.70 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.04 | **1.02** | -0.03 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.85 | 0.79 | -0.01 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.30 | -0.04 | 0.21 | -0.46 | -0.04 | -0.08 | 0.02 | 0.12 | 0.04 | 0.12 | 0.21 | 0.06 | -0.12 | 0.34 | 0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.85 | 1.96% | 1.24% | 9.8% |
| 2 | 0.52 | 0.82 | 2.09% | 0.95% | 7.6% |
| 5 | 0.60 | 0.86 | 2.34% | 0.77% | 6.1% |
| 10 | 0.68 | 0.91 | 2.63% | 0.63% | 5.0% |
| 20 | 0.79 | 0.99 | 3.04% | 0.52% | 4.1% |
| 40 | 0.84 | 1.02 | 3.20% | 0.46% | 3.7% |
| 60 | 0.85 | 1.04 | 3.26% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.12 | -0.12 | -0.11 | -0.11 | -0.10 | -0.10 | -0.10 | -0.07 | -0.07 | -0.08 | -0.09 | -0.12 | -0.12 | -0.13 | -0.12 | -0.14 | -0.15 | -0.11 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 2.99 | 2.79 | 3.12 | 2.68 | 2.99 | 2.79 |
| 2013 | -0.12 | 1.15 | 0.96 | 1.80 | 1.38 | 1.15 | 0.96 |
| 2014 | -0.29 | 2.05 | 1.84 | 2.55 | 2.12 | 2.05 | 1.84 |
| 2015 | -0.32 | 1.45 | 1.23 | 0.94 | 0.53 | 1.45 | 1.23 |
| 2016 | 0.64 | 2.15 | 1.94 | 1.16 | 0.76 | 2.15 | 1.94 |
| 2017 | -0.33 | -0.83 | -1.01 | -1.26 | -1.63 | -0.83 | -1.01 |
| 2018 | 0.07 | 1.33 | 1.12 | 0.93 | 0.51 | 1.33 | 1.12 |
| 2019 | -0.21 | 0.88 | 0.68 | 0.82 | 0.46 | 0.88 | 0.68 |
| 2020 | -0.57 | -0.92 | -1.09 | -1.27 | -1.57 | -0.92 | -1.09 |
| 2021 | -0.17 | 1.33 | 1.21 | 1.21 | 0.93 | 1.33 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.04

- Top 1% of name-days: -5% of the gross P&L (24% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.95% against 3.96%).
- Against the market: long side 0.82% a year (Sharpe 0.32), short side 3.13% (Sharpe 0.78; positive = its names lagged the market); long share 21%. Raw: long 8.69%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 4.20% | 1.04 | 0.64 |
| mid | -9% | -0.36% | -0.12 | 0.35 |
| high | 3% | 0.11% | 0.29 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.232% | -5.9% | 564 |
| CVM@2004-01-02 | CVM | -0.160% | -4.1% | 587 |
| KERX@2004-01-02 | KERX | 0.149% | 3.8% | 927 |
| EOLS@2018-02-08 | EOLS | 0.147% | 3.7% | 273 |
| ESPR@2013-06-26 | ESPR | 0.133% | 3.4% | 1761 |
| MJES@2005-01-26 | PTE | 0.130% | 3.3% | 271 |
| GTT@2013-06-17 | GTT | 0.125% | 3.2% | 818 |
| CYRX@2015-07-24 | CYRX | -0.120% | -3.0% | 587 |
| CWEI@2004-01-02 |  | -0.120% | -3.0% | 1340 |
| ZYNE@2015-08-05 | ZYNE | 0.117% | 3.0% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00658 | 168.1% | -1.1060% | -2.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01315 | 72.5% | -0.9538% | -2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00987 | -81.2% | 0.8012% | 2.0% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00481 | 151.2% | -0.7270% | -1.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00901 | 76.3% | -0.6880% | -1.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00718 | 86.9% | -0.6239% | -1.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01180 | 52.4% | -0.6182% | -1.6% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.01050 | 52.4% | -0.5505% | -1.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01158 | 47.2% | -0.5468% | -1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00867 | -62.9% | 0.5453% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: -57% of the gross P&L (24% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 3.60% against 3.44%).
- Against the market: long side 0.55% a year (Sharpe 0.19), short side 2.88% (Sharpe 0.66; positive = its names lagged the market); long share 16%. Raw: long 8.42%, short -4.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 3.49% | 0.87 | 0.64 |
| mid | -4% | -0.14% | -0.05 | 0.36 |
| high | 3% | 0.09% | 0.51 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.212% | -6.1% | 1410 |
| STRP@2013-08-01 |  | -0.211% | -6.1% | 495 |
| CWEI@2004-01-02 |  | -0.203% | -5.9% | 1197 |
| KERX@2004-01-02 | KERX | 0.161% | 4.7% | 695 |
| ZGNX@2010-11-23 | ZGNX | -0.157% | -4.6% | 1335 |
| NVTL@2004-01-02 | INSG | -0.143% | -4.1% | 286 |
| USNA@2004-01-02 | USNA | -0.137% | -4.0% | 2517 |
| CRC@2014-12-01 | CRC | 0.125% | 3.6% | 349 |
| AAOI@2013-09-26 | AAOI | -0.119% | -3.5% | 1126 |
| CVM@2004-01-02 | CVM | -0.117% | -3.4% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01040 | 193.5% | -2.0131% | -5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00858 | 172.2% | -1.4772% | -4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00583 | 151.2% | -0.8819% | -2.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01108 | 72.5% | -0.8040% | -2.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00936 | -78.8% | 0.7373% | 2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00882 | -81.2% | 0.7160% | 2.1% | yes |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01098 | -62.9% | 0.6909% | 2.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00904 | 76.3% | -0.6900% | -2.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.01057 | 61.6% | -0.6512% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00736 | 87.7% | -0.6460% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.05 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **72,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
