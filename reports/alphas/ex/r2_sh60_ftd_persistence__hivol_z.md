# r2_sh60_ftd_persistence__hivol_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; names with above-median volatility only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.74 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.90 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 25% / -36% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.81 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 2.46% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 2.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.34 |
| residual Sharpe after momentum and reversal | 0.74 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.67 |
| rank IC x 100 | -0.23 | 0.01 |
| IC t-stat | -1.81 | 0.06 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.92 |
| Sharpe, gross, best-net half-life | 0.79 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.79 | **0.74** | 0.04 | 0.06 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.34 | 0.07 | 0.14 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.00 | -0.29 | 0.02 | 0.14 | -0.50 | 0.02 | -0.10 | 0.12 | 0.13 | -0.04 | 0.06 | 0.17 | 0.02 | -0.03 | 0.37 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.45 | 0.24% | 1.45% | 11.5% |
| 2 | 0.18 | 0.50 | 0.77% | 1.11% | 8.8% |
| 5 | 0.29 | 0.56 | 1.18% | 0.88% | 7.0% |
| 10 | 0.38 | 0.62 | 1.55% | 0.70% | 5.6% |
| 20 | 0.50 | 0.70 | 2.01% | 0.57% | 4.6% |
| 40 | 0.58 | 0.76 | 2.31% | 0.50% | 4.0% |
| 60 | 0.61 | 0.79 | 2.46% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.24 | -0.27 | -0.24 | -0.21 | -0.24 | -0.24 | -0.23 | -0.23 | -0.20 | -0.19 | -0.22 | -0.21 | -0.20 | -0.21 | -0.20 | -0.22 | -0.21 | -0.23 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | 1.47 | 1.28 | 1.67 | 1.23 | 1.47 | 1.28 |
| 2013 | -0.47 | 0.50 | 0.28 | 0.89 | 0.42 | 0.50 | 0.28 |
| 2014 | 0.01 | 3.54 | 3.32 | 3.89 | 3.38 | 3.54 | 3.32 |
| 2015 | -0.51 | 1.65 | 1.40 | 1.13 | 0.62 | 1.65 | 1.40 |
| 2016 | 0.31 | 1.41 | 1.17 | 0.26 | -0.22 | 1.41 | 1.17 |
| 2017 | -0.31 | 0.11 | -0.11 | -0.82 | -1.30 | 0.11 | -0.11 |
| 2018 | 0.20 | 0.92 | 0.69 | 1.19 | 0.66 | 0.92 | 0.69 |
| 2019 | -0.29 | 0.91 | 0.68 | 0.50 | 0.07 | 0.91 | 0.68 |
| 2020 | -0.24 | -1.23 | -1.42 | -1.63 | -1.96 | -1.23 | -1.42 |
| 2021 | -0.61 | 0.60 | 0.50 | -0.05 | -0.30 | 0.60 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.79

- Top 1% of name-days: -29% of the gross P&L (25% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.40% against 3.20%).
- Against the market: long side 0.59% a year (Sharpe 0.18), short side 2.63% (Sharpe 0.50; positive = its names lagged the market); long share 18%. Raw: long 8.44%, short -5.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 3.29% | 1.01 | 0.38 |
| mid | 34% | 1.09% | 0.50 | 0.36 |
| high | -37% | -1.18% | -0.43 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.271% | -8.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.205% | -6.4% | 2328 |
| GME@2004-01-02 | GME | -0.185% | -5.8% | 2285 |
| STRP@2013-08-01 |  | -0.161% | -5.0% | 565 |
| NVAX@2004-01-02 | NVAX | -0.152% | -4.8% | 985 |
| BLNK@2018-02-14 | BLNK | -0.144% | -4.5% | 336 |
| X@2004-01-02 | X | -0.131% | -4.1% | 2517 |
| CVM@2004-01-02 | CVM | -0.131% | -4.1% | 588 |
| KERX@2004-01-02 | KERX | 0.122% | 3.8% | 991 |
| EOLS@2018-02-08 | EOLS | 0.115% | 3.6% | 274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00684 | 199.7% | -1.3656% | -4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00474 | 168.1% | -0.7975% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00221 | 295.4% | 0.6543% | 2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00839 | 72.5% | -0.6088% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00215 | 281.1% | 0.6034% | 1.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00713 | -81.2% | 0.5791% | 1.8% | yes |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00968 | 56.7% | -0.5495% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00402 | 134.8% | -0.5422% | -1.7% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00963 | 55.9% | -0.5382% | -1.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00640 | 76.3% | -0.4887% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -223% of the gross P&L (21% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 2.36% against 1.94%).
- Against the market: long side 0.50% a year (Sharpe 0.13), short side 1.43% (Sharpe 0.25; positive = its names lagged the market); long share 26%. Raw: long 8.36%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 2.77% | 0.89 | 0.36 |
| mid | 25% | 0.48% | 0.21 | 0.37 |
| high | -68% | -1.31% | -0.45 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.250% | -12.9% | 2505 |
| AVII@2004-01-02 | SRPT | -0.199% | -10.3% | 2185 |
| ITCI@2014-01-31 | ITCI | -0.175% | -9.0% | 1533 |
| GME@2004-01-02 | GME | -0.174% | -9.0% | 2143 |
| NVAX@2004-01-02 | NVAX | -0.169% | -8.7% | 985 |
| CWEI@2004-01-02 |  | -0.159% | -8.2% | 1337 |
| STRP@2013-08-01 | STRP | -0.147% | -7.6% | 432 |
| SOLR@2008-07-24 |  | 0.139% | 7.2% | 506 |
| IPOA@2017-09-29 | SPCE | -0.137% | -7.0% | 545 |
| ZGNX@2010-11-23 | ZGNX | -0.132% | -6.8% | 1535 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00857 | 193.5% | -1.6587% | -8.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00653 | 199.7% | -1.3034% | -6.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00685 | 172.2% | -1.1793% | -6.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00825 | 97.6% | -0.8055% | -4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00237 | 295.4% | 0.6992% | 3.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00910 | 72.5% | -0.6600% | -3.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00675 | -92.8% | 0.6259% | 3.2% | yes |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00763 | -78.8% | 0.6011% | 3.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00877 | -64.0% | 0.5612% | 2.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00410 | 134.8% | -0.5526% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.10 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **72,963**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
