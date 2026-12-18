# r2_sh60_ftd_persistence__n126_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.83 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -104% / 24% / -46% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.76% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 1.99% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.42 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.65 | 0.39 |
| residual Sharpe after momentum and reversal | 0.64 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.56 |
| rank IC x 100 | -0.17 | 0.39 |
| IC t-stat | -1.11 | 3.63 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.05 |
| Sharpe, gross, best-net half-life | 0.67 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.29 |
| best-net half-life | 40 | 20 |
| style R² | 0.50 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.64** | 0.02 | 0.06 | 0.00 |
| unsmoothed (h0) | 0.65 | 0.58 | 0.02 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.40 | 0.04 | 0.14 | -0.59 | -0.04 | -0.07 | 0.08 | 0.17 | 0.01 | 0.10 | 0.24 | 0.08 | -0.10 | 0.50 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.65 | 1.16% | 1.02% | 8.1% |
| 2 | 0.40 | 0.69 | 1.51% | 0.80% | 6.3% |
| 5 | 0.44 | 0.68 | 1.61% | 0.65% | 5.1% |
| 10 | 0.45 | 0.67 | 1.64% | 0.53% | 4.2% |
| 20 | 0.48 | 0.68 | 1.75% | 0.45% | 3.6% |
| 40 | 0.49 | 0.67 | 1.76% | 0.41% | 3.3% |
| 60 | 0.48 | 0.67 | 1.74% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.15 | -0.18 | -0.16 | -0.14 | -0.14 | -0.17 | -0.17 | -0.17 | -0.17 | -0.18 | -0.20 | -0.19 | -0.18 | -0.20 | -0.21 | -0.20 | -0.20 | -0.21 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 2.13 | 1.76 | 1.85 | 1.40 | 1.55 | 1.32 |
| 2013 | -0.38 | 0.67 | 0.32 | 0.72 | 0.29 | 0.28 | 0.04 |
| 2014 | -0.22 | 3.25 | 2.83 | 3.46 | 2.95 | 3.01 | 2.77 |
| 2015 | -0.67 | 2.19 | 1.81 | 2.08 | 1.63 | 2.30 | 2.05 |
| 2016 | 0.74 | 1.62 | 1.26 | 1.71 | 1.28 | 1.93 | 1.70 |
| 2017 | -0.18 | 0.03 | -0.33 | -0.13 | -0.56 | 0.33 | 0.10 |
| 2018 | -0.23 | 0.73 | 0.33 | 0.75 | 0.28 | 0.36 | 0.12 |
| 2019 | -0.03 | 0.76 | 0.39 | 0.76 | 0.32 | 0.55 | 0.30 |
| 2020 | -0.45 | -1.52 | -1.76 | -1.52 | -1.81 | -1.42 | -1.60 |
| 2021 | -0.15 | 0.31 | 0.16 | 0.25 | 0.07 | 0.46 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: -104% of the gross P&L (24% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.93% against 2.55%).
- Against the market: long side 0.42% a year (Sharpe 0.23), short side 2.10% (Sharpe 0.51; positive = its names lagged the market); long share 17%. Raw: long 8.29%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 3.00% | 1.02 | 0.35 |
| mid | 28% | 0.72% | 0.41 | 0.35 |
| high | -46% | -1.17% | -0.48 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.205% | -8.0% | 2501 |
| AVII@2004-01-02 | SRPT | -0.167% | -6.5% | 2328 |
| GME@2004-01-02 | GME | -0.143% | -5.6% | 2285 |
| CWEI@2004-01-02 |  | -0.108% | -4.2% | 1324 |
| NVAX@2004-01-02 | NVAX | -0.105% | -4.1% | 985 |
| LCC@2005-09-27 | AAL | -0.094% | -3.7% | 2516 |
| STRP@2013-08-01 |  | -0.089% | -3.5% | 565 |
| BLNK@2018-02-14 | BLNK | -0.086% | -3.4% | 336 |
| W@2014-10-02 | W | -0.086% | -3.4% | 1574 |
| RAD@2004-01-02 | RAD | -0.082% | -3.2% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00478 | 193.5% | -0.9242% | -3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00386 | 199.7% | -0.7706% | -3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00340 | 168.1% | -0.5721% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00296 | 172.2% | -0.5102% | -2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00486 | 97.6% | -0.4749% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00318 | 134.8% | -0.4289% | -1.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00528 | 72.5% | -0.3833% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00126 | 281.1% | 0.3534% | 1.4% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00446 | -78.8% | 0.3518% | 1.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00364 | -92.8% | 0.3378% | 1.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: -125% of the gross P&L (25% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.82% against 2.43%).
- Against the market: long side 0.46% a year (Sharpe 0.25), short side 1.93% (Sharpe 0.47; positive = its names lagged the market); long share 19%. Raw: long 8.33%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 3.05% | 1.04 | 0.35 |
| mid | 27% | 0.65% | 0.37 | 0.35 |
| high | -53% | -1.28% | -0.52 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.201% | -8.3% | 2501 |
| AVII@2004-01-02 | SRPT | -0.173% | -7.1% | 2328 |
| GME@2004-01-02 | GME | -0.148% | -6.1% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.114% | -4.7% | 985 |
| CWEI@2004-01-02 |  | -0.097% | -4.0% | 1324 |
| LCC@2005-09-27 | AAL | -0.094% | -3.9% | 2516 |
| USNA@2004-01-02 | USNA | -0.091% | -3.7% | 2501 |
| IPOA@2017-09-29 | SPCE | -0.088% | -3.6% | 545 |
| STRP@2013-08-01 |  | -0.087% | -3.6% | 565 |
| BLNK@2018-02-14 | BLNK | -0.085% | -3.5% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00497 | 193.5% | -0.9618% | -4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00383 | 199.7% | -0.7643% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00430 | 172.2% | -0.7414% | -3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00519 | 97.6% | -0.5064% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00264 | 168.1% | -0.4437% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00319 | 134.8% | -0.4302% | -1.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00537 | 72.5% | -0.3892% | -1.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00459 | -78.8% | 0.3616% | 1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00404 | -87.3% | 0.3525% | 1.5% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00125 | 281.1% | 0.3500% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.04 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **72,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
