# r2_sh60_ftd_persistence__tail10_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; tail book: raw = -fd_42 where fd_42 >= 0.1, else 0; z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.66 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.87 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 27% / -50% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.37 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 2.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.45 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.54 | 0.39 |
| residual Sharpe after momentum and reversal | 0.66 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.61 |
| rank IC x 100 | -0.51 | 0.06 |
| IC t-stat | -2.37 | 0.45 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.05 |
| Sharpe, gross, best-net half-life | 0.71 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.36 |
| best-net half-life | 40 | 20 |
| style R² | 0.41 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.71 | **0.66** | 0.06 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.42 | 0.09 | 0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.34 | 0.05 | 0.11 | -0.52 | 0.03 | -0.09 | 0.12 | 0.16 | -0.05 | 0.05 | 0.19 | 0.04 | -0.03 | 0.41 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.54 | 1.09% | 0.84% | 6.7% |
| 2 | 0.30 | 0.53 | 1.21% | 0.67% | 5.3% |
| 5 | 0.38 | 0.59 | 1.54% | 0.59% | 4.7% |
| 10 | 0.45 | 0.65 | 1.82% | 0.53% | 4.2% |
| 20 | 0.52 | 0.70 | 2.06% | 0.47% | 3.8% |
| 40 | 0.54 | 0.71 | 2.13% | 0.44% | 3.5% |
| 60 | 0.54 | 0.71 | 2.11% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.50 | -0.52 | -0.53 | -0.51 | -0.53 | -0.51 | -0.49 | -0.48 | -0.46 | -0.46 | -0.47 | -0.46 | -0.49 | -0.49 | -0.49 | -0.50 | -0.51 | -0.51 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | 1.60 | 1.40 | 2.00 | 1.70 | 1.60 | 1.40 |
| 2013 | -0.78 | 0.69 | 0.48 | 0.51 | 0.17 | 0.69 | 0.48 |
| 2014 | -0.61 | 3.25 | 3.02 | 3.21 | 2.85 | 3.25 | 3.02 |
| 2015 | -1.22 | 1.63 | 1.40 | 1.38 | 1.03 | 1.63 | 1.40 |
| 2016 | 0.18 | 1.29 | 1.06 | -0.49 | -0.82 | 1.29 | 1.06 |
| 2017 | -0.55 | -0.28 | -0.50 | -0.74 | -1.05 | -0.28 | -0.50 |
| 2018 | -0.04 | 1.17 | 0.94 | 1.45 | 1.08 | 1.17 | 0.94 |
| 2019 | -0.37 | 0.98 | 0.76 | 1.60 | 1.29 | 0.98 | 0.76 |
| 2020 | 0.05 | -1.37 | -1.55 | -1.51 | -1.75 | -1.37 | -1.55 |
| 2021 | -1.05 | 0.49 | 0.39 | 0.34 | 0.19 | 0.49 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.71

- Top 1% of name-days: -94% of the gross P&L (27% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 3.23% against 2.81%).
- Against the market: long side 0.32% a year (Sharpe 0.13), short side 2.49% (Sharpe 0.52; positive = its names lagged the market); long share 11%. Raw: long 8.18%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 2.66% | 0.98 | 0.34 |
| mid | 51% | 1.45% | 0.73 | 0.36 |
| high | -46% | -1.29% | -0.51 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.212% | -7.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.176% | -6.3% | 2328 |
| STRP@2013-08-01 |  | -0.173% | -6.1% | 565 |
| GME@2004-01-02 | GME | -0.152% | -5.4% | 2285 |
| W@2014-10-02 | W | -0.136% | -4.8% | 1574 |
| RH@2012-11-02 | RH | -0.117% | -4.2% | 2055 |
| NVAX@2004-01-02 | NVAX | -0.115% | -4.1% | 985 |
| SPWRA@2008-09-30 | SPWR | -0.109% | -3.9% | 2331 |
| BLNK@2018-02-14 | BLNK | -0.107% | -3.8% | 336 |
| X@2004-01-02 | X | -0.104% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00485 | 199.7% | -0.9682% | -3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00413 | 151.2% | -0.6243% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00343 | 168.1% | -0.5768% | -2.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00573 | 86.9% | -0.4974% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00333 | 134.8% | -0.4494% | -1.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00586 | 72.5% | -0.4252% | -1.5% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00737 | 56.7% | -0.4185% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00242 | 171.6% | -0.4153% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00504 | -81.2% | 0.4089% | 1.5% | yes |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00721 | 55.9% | -0.4030% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -179% of the gross P&L (29% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.55% against 2.18%).
- Against the market: long side 0.24% a year (Sharpe 0.09), short side 1.92% (Sharpe 0.38; positive = its names lagged the market); long share 11%. Raw: long 8.10%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 2.32% | 0.85 | 0.33 |
| mid | 56% | 1.23% | 0.59 | 0.36 |
| high | -62% | -1.36% | -0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.207% | -9.5% | 2328 |
| STRP@2013-08-01 |  | -0.196% | -9.0% | 565 |
| TSLA@2010-06-29 | TSLA | -0.186% | -8.5% | 2517 |
| W@2014-10-02 | W | -0.161% | -7.4% | 1574 |
| CWEI@2004-01-02 |  | -0.147% | -6.7% | 1340 |
| GME@2004-01-02 | GME | -0.137% | -6.3% | 2252 |
| BLNK@2018-02-14 | BLNK | -0.113% | -5.2% | 336 |
| IPOA@2017-09-29 | SPCE | -0.110% | -5.0% | 545 |
| RH@2012-11-02 | RH | -0.109% | -5.0% | 2055 |
| JWN@2004-01-02 | JWN | -0.106% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00673 | 151.2% | -1.0174% | -4.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00464 | 199.7% | -0.9259% | -4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00381 | 168.1% | -0.6403% | -2.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00588 | 97.6% | -0.5745% | -2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00506 | -92.8% | 0.4695% | 2.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00388 | 114.4% | -0.4433% | -2.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00694 | -62.9% | 0.4369% | 2.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00669 | -64.0% | 0.4282% | 2.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00460 | 86.9% | -0.4000% | -1.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00451 | 85.8% | -0.3869% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.31 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **72,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
