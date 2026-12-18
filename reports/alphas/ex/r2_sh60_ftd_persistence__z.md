# r2_sh60_ftd_persistence__z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; z transform (more persistent fails weigh more).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 23% / -43% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 2.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.37 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.43 | 0.27 |
| residual Sharpe after momentum and reversal | 0.65 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.50 |
| rank IC x 100 | -0.26 | 0.25 |
| IC t-stat | -1.76 | 2.68 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.72 |
| Sharpe, gross, best-net half-life | 0.68 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.65** | 0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.43 | 0.33 | 0.05 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.38 | 0.04 | 0.14 | -0.57 | -0.02 | -0.08 | 0.10 | 0.15 | -0.02 | 0.08 | 0.22 | 0.06 | -0.07 | 0.48 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.43 | 0.16% | 1.11% | 8.8% |
| 2 | 0.16 | 0.48 | 0.54% | 0.88% | 7.0% |
| 5 | 0.24 | 0.52 | 0.82% | 0.72% | 5.7% |
| 10 | 0.31 | 0.55 | 1.06% | 0.59% | 4.7% |
| 20 | 0.40 | 0.61 | 1.41% | 0.49% | 3.9% |
| 40 | 0.47 | 0.66 | 1.66% | 0.43% | 3.4% |
| 60 | 0.49 | 0.68 | 1.78% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.25 | -0.27 | -0.26 | -0.24 | -0.25 | -0.27 | -0.28 | -0.26 | -0.25 | -0.25 | -0.27 | -0.26 | -0.26 | -0.27 | -0.26 | -0.27 | -0.26 | -0.27 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 1.54 | 1.32 | 1.87 | 1.41 | 1.54 | 1.32 |
| 2013 | -0.56 | 0.39 | 0.15 | 0.97 | 0.48 | 0.39 | 0.15 |
| 2014 | -0.21 | 3.42 | 3.18 | 3.65 | 3.10 | 3.42 | 3.18 |
| 2015 | -0.70 | 1.63 | 1.38 | 1.36 | 0.86 | 1.63 | 1.38 |
| 2016 | 0.38 | 1.71 | 1.46 | 0.36 | -0.10 | 1.71 | 1.46 |
| 2017 | -0.17 | 0.03 | -0.20 | -0.78 | -1.24 | 0.03 | -0.20 |
| 2018 | 0.01 | 0.84 | 0.59 | 0.97 | 0.41 | 0.84 | 0.59 |
| 2019 | -0.18 | 0.96 | 0.71 | 0.90 | 0.42 | 0.96 | 0.71 |
| 2020 | -0.40 | -1.69 | -1.87 | -2.00 | -2.33 | -1.69 | -1.87 |
| 2021 | -0.44 | 0.55 | 0.45 | 0.11 | -0.11 | 0.55 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -66% of the gross P&L (23% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.75% against 2.45%).
- Against the market: long side 0.40% a year (Sharpe 0.21), short side 2.04% (Sharpe 0.51; positive = its names lagged the market); long share 17%. Raw: long 8.26%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 3.04% | 1.02 | 0.36 |
| mid | 29% | 0.70% | 0.38 | 0.35 |
| high | -53% | -1.29% | -0.54 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.201% | -8.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.152% | -6.2% | 2328 |
| GME@2004-01-02 | GME | -0.141% | -5.8% | 2285 |
| STRP@2013-08-01 |  | -0.137% | -5.6% | 565 |
| NVAX@2004-01-02 | NVAX | -0.108% | -4.4% | 985 |
| X@2004-01-02 | X | -0.106% | -4.3% | 2517 |
| BLNK@2018-02-14 | BLNK | -0.101% | -4.1% | 336 |
| CVM@2004-01-02 | CVM | -0.089% | -3.6% | 588 |
| W@2014-10-02 | W | -0.089% | -3.6% | 1574 |
| EOLS@2018-02-08 | EOLS | 0.082% | 3.3% | 274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00449 | 199.7% | -0.8965% | -3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00347 | 168.1% | -0.5827% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00152 | 281.1% | 0.4270% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00274 | 151.2% | -0.4146% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00306 | 134.8% | -0.4120% | -1.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00552 | 72.5% | -0.4000% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00465 | -81.2% | 0.3772% | 1.5% | yes |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00655 | 56.7% | -0.3719% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00124 | 295.4% | 0.3671% | 1.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00422 | 86.9% | -0.3662% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -222% of the gross P&L (25% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.90% against 1.52%).
- Against the market: long side 0.16% a year (Sharpe 0.08), short side 1.33% (Sharpe 0.34; positive = its names lagged the market); long share 11%. Raw: long 8.02%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 166% | 2.53% | 0.92 | 0.34 |
| mid | 16% | 0.25% | 0.14 | 0.36 |
| high | -82% | -1.25% | -0.53 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.177% | -11.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.162% | -10.7% | 2328 |
| GME@2004-01-02 | GME | -0.135% | -8.9% | 2252 |
| STRP@2013-08-01 |  | -0.127% | -8.4% | 565 |
| NVAX@2004-01-02 | NVAX | -0.121% | -8.0% | 985 |
| CWEI@2004-01-02 |  | -0.109% | -7.2% | 1340 |
| ITCI@2014-01-31 | ITCI | -0.104% | -6.9% | 1595 |
| SOLR@2008-07-24 |  | 0.095% | 6.3% | 506 |
| BLNK@2018-02-14 | BLNK | -0.091% | -6.0% | 336 |
| JWN@2004-01-02 | JWN | -0.088% | -5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00519 | 193.5% | -1.0049% | -6.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00429 | 199.7% | -0.8566% | -5.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00429 | 172.2% | -0.7395% | -4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00355 | 151.2% | -0.5368% | -3.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00535 | 97.6% | -0.5221% | -3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00304 | 134.8% | -0.4099% | -2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00431 | -92.8% | 0.3998% | 2.6% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00135 | 295.4% | 0.3985% | 2.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00528 | 72.5% | -0.3827% | -2.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00571 | -64.0% | 0.3658% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.10 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **72,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
