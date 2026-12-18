# r2_sh60_ftd_persistence__n126_bp1_small_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, c = 0.01%, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.90 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.97 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 20% / -8% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 2.29% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 1.88% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.68 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.78 | 0.61 |
| residual Sharpe after momentum and reversal | 0.90 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.78 |
| rank IC x 100 | 0.05 | 0.29 |
| IC t-stat | 0.40 | 2.30 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.74 |
| Sharpe, gross, best-net half-life | 0.89 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.90 | **0.90** | -0.04 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.78 | 0.77 | -0.04 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.01 | -0.36 | -0.02 | 0.19 | -0.50 | -0.05 | -0.06 | 0.01 | 0.16 | 0.07 | 0.15 | 0.27 | 0.09 | -0.18 | 0.40 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.78 | 1.13% | 1.30% | 10.3% |
| 2 | 0.46 | 0.83 | 1.56% | 1.04% | 8.2% |
| 5 | 0.58 | 0.90 | 1.93% | 0.82% | 6.5% |
| 10 | 0.64 | 0.90 | 2.11% | 0.64% | 5.1% |
| 20 | 0.67 | 0.90 | 2.23% | 0.51% | 4.0% |
| 40 | 0.68 | 0.88 | 2.24% | 0.43% | 3.4% |
| 60 | 0.69 | 0.89 | 2.29% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.03 | 0.05 | 0.05 | 0.07 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.01 | -0.00 | -0.02 | -0.03 | -0.02 | -0.05 | -0.06 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.61 | 2.22 | 2.50 | 1.81 | 2.72 | 2.45 |
| 2013 | 0.42 | 0.15 | -0.16 | 1.04 | 0.50 | 0.26 | 0.03 |
| 2014 | -0.23 | 2.32 | 1.99 | 1.75 | 1.21 | 2.30 | 2.07 |
| 2015 | -0.31 | 1.85 | 1.54 | 1.65 | 1.17 | 1.80 | 1.57 |
| 2016 | 0.84 | 2.66 | 2.37 | 2.50 | 2.00 | 2.74 | 2.52 |
| 2017 | -0.20 | -0.05 | -0.36 | -0.65 | -1.17 | -0.12 | -0.33 |
| 2018 | 0.21 | 1.20 | 0.89 | 1.04 | 0.50 | 1.09 | 0.85 |
| 2019 | -0.06 | 0.37 | 0.05 | 0.28 | -0.20 | 0.06 | -0.19 |
| 2020 | -0.50 | -1.07 | -1.28 | -0.94 | -1.29 | -1.10 | -1.27 |
| 2021 | -0.09 | 1.01 | 0.83 | 0.65 | 0.33 | 1.06 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.90

- Top 1% of name-days: -38% of the gross P&L (20% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.09% against 3.00%).
- Against the market: long side 0.83% a year (Sharpe 0.33), short side 2.16% (Sharpe 0.64; positive = its names lagged the market); long share 28%. Raw: long 8.70%, short -5.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 3.06% | 0.87 | 0.65 |
| mid | -3% | -0.10% | -0.04 | 0.34 |
| high | 2% | 0.05% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.121% | -4.0% | 564 |
| SPWRA@2008-09-30 | SPWR | -0.117% | -3.9% | 2329 |
| CWEI@2004-01-02 |  | -0.115% | -3.8% | 1324 |
| EOLS@2018-02-08 | EOLS | 0.102% | 3.4% | 273 |
| MAXR@2017-10-10 | MAXR | -0.099% | -3.3% | 604 |
| ESPR@2013-06-26 | ESPR | 0.097% | 3.2% | 1761 |
| GTT@2013-06-17 | GTT | 0.089% | 3.0% | 818 |
| ZYNE@2015-08-05 | ZYNE | 0.087% | 2.9% | 630 |
| CWH@2016-10-07 | CWH | -0.086% | -2.9% | 1069 |
| PTC@2004-01-02 | PAR | -0.085% | -2.8% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00521 | 171.6% | -0.8940% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00424 | 168.1% | -0.7133% | -2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00457 | 130.0% | -0.5945% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00273 | 193.5% | -0.5275% | -1.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00665 | 72.5% | -0.4820% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00196 | 230.9% | 0.4517% | 1.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00418 | 106.0% | -0.4428% | -1.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00575 | -75.9% | 0.4363% | 1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00466 | -87.3% | 0.4073% | 1.4% | yes |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.00706 | 55.4% | -0.3909% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -91% of the gross P&L (19% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.93% against 2.68%).
- Against the market: long side 0.98% a year (Sharpe 0.38), short side 1.69% (Sharpe 0.47; positive = its names lagged the market); long share 37%. Raw: long 8.85%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 2.73% | 0.78 | 0.66 |
| mid | -4% | -0.10% | -0.04 | 0.34 |
| high | 2% | 0.05% | 0.50 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.144% | -5.4% | 1181 |
| AIMT@2015-08-06 | AIMT | -0.107% | -4.0% | 817 |
| SPWRA@2008-09-30 | SPWR | -0.107% | -4.0% | 819 |
| STRP@2013-08-01 |  | -0.103% | -3.8% | 495 |
| USNA@2004-01-02 | USNA | -0.102% | -3.8% | 2501 |
| EBIX@2004-01-02 | EBIX | -0.096% | -3.6% | 2490 |
| BOFI@2005-03-15 | AX | -0.094% | -3.5% | 1971 |
| MAXR@2017-10-10 | MAXR | -0.094% | -3.5% | 389 |
| EOLS@2018-02-08 | EOLS | 0.094% | 3.5% | 273 |
| NBR@2004-01-02 | NBR | -0.086% | -3.2% | 331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00678 | 193.5% | -1.3110% | -4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00665 | 171.6% | -1.1412% | -4.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00452 | 172.2% | -0.7783% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00449 | 168.1% | -0.7551% | -2.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00556 | 124.5% | -0.6917% | -2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00522 | 130.0% | -0.6781% | -2.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00606 | 82.2% | -0.4978% | -1.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00681 | 72.5% | -0.4943% | -1.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00607 | -75.9% | 0.4608% | 1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00485 | 92.4% | -0.4481% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.20 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **73,061**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
