# r2_sh60_ftd_persistence__n63_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 63 dates, z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.81 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 23% / -48% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.84% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 2.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.38 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.53 | 0.33 |
| residual Sharpe after momentum and reversal | 0.67 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.52 |
| rank IC x 100 | -0.23 | 0.31 |
| IC t-stat | -1.55 | 3.13 |
| P&L t-stat, gross, unsmoothed | 1.48 | 0.89 |
| Sharpe, gross, best-net half-life | 0.69 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.67** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.53 | 0.44 | 0.04 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | -0.39 | 0.04 | 0.14 | -0.58 | -0.03 | -0.07 | 0.09 | 0.16 | -0.01 | 0.09 | 0.23 | 0.07 | -0.08 | 0.49 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.53 | 0.57% | 1.06% | 8.4% |
| 2 | 0.26 | 0.57 | 0.94% | 0.83% | 6.6% |
| 5 | 0.34 | 0.60 | 1.18% | 0.68% | 5.4% |
| 10 | 0.40 | 0.63 | 1.39% | 0.55% | 4.4% |
| 20 | 0.46 | 0.66 | 1.62% | 0.47% | 3.7% |
| 40 | 0.49 | 0.68 | 1.75% | 0.42% | 3.4% |
| 60 | 0.51 | 0.69 | 1.84% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.24 | -0.22 | -0.21 | -0.20 | -0.22 | -0.22 | -0.21 | -0.21 | -0.22 | -0.24 | -0.23 | -0.22 | -0.24 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 1.58 | 1.37 | 1.99 | 1.54 | 1.58 | 1.37 |
| 2013 | -0.50 | 0.35 | 0.11 | 1.08 | 0.62 | 0.35 | 0.11 |
| 2014 | -0.22 | 3.33 | 3.09 | 3.77 | 3.23 | 3.33 | 3.09 |
| 2015 | -0.71 | 1.84 | 1.59 | 1.49 | 1.01 | 1.84 | 1.59 |
| 2016 | 0.61 | 1.91 | 1.67 | 0.73 | 0.28 | 1.91 | 1.67 |
| 2017 | -0.27 | 0.20 | -0.03 | -0.74 | -1.19 | 0.20 | -0.03 |
| 2018 | -0.08 | 0.79 | 0.54 | 0.92 | 0.40 | 0.79 | 0.54 |
| 2019 | -0.03 | 0.77 | 0.52 | 1.24 | 0.79 | 0.77 | 0.52 |
| 2020 | -0.43 | -1.63 | -1.81 | -2.01 | -2.31 | -1.63 | -1.81 |
| 2021 | -0.35 | 0.51 | 0.41 | 0.22 | 0.01 | 0.51 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -72% of the gross P&L (23% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.78% against 2.50%).
- Against the market: long side 0.44% a year (Sharpe 0.23), short side 2.05% (Sharpe 0.51; positive = its names lagged the market); long share 18%. Raw: long 8.30%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 3.06% | 1.02 | 0.36 |
| mid | 31% | 0.77% | 0.42 | 0.35 |
| high | -53% | -1.33% | -0.57 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.211% | -8.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.148% | -5.9% | 2328 |
| GME@2004-01-02 | GME | -0.133% | -5.3% | 2285 |
| STRP@2013-08-01 |  | -0.130% | -5.2% | 565 |
| X@2004-01-02 | X | -0.107% | -4.3% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.106% | -4.2% | 985 |
| BLNK@2018-02-14 | BLNK | -0.095% | -3.8% | 336 |
| CVM@2004-01-02 | CVM | -0.089% | -3.6% | 588 |
| W@2014-10-02 | W | -0.086% | -3.4% | 1574 |
| Z@2011-07-20 | Z | -0.085% | -3.4% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00424 | 199.7% | -0.8467% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00361 | 168.1% | -0.6061% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00150 | 281.1% | 0.4211% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00295 | 134.8% | -0.3973% | -1.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00545 | 72.5% | -0.3955% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00448 | -81.2% | 0.3637% | 1.5% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00240 | 151.2% | -0.3624% | -1.5% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00638 | 56.7% | -0.3621% | -1.5% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00624 | 55.9% | -0.3484% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00115 | 295.4% | 0.3405% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -167% of the gross P&L (25% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.29% against 1.88%).
- Against the market: long side 0.23% a year (Sharpe 0.12), short side 1.62% (Sharpe 0.41; positive = its names lagged the market); long share 12%. Raw: long 8.10%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 145% | 2.73% | 0.96 | 0.34 |
| mid | 24% | 0.45% | 0.25 | 0.36 |
| high | -69% | -1.30% | -0.54 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.195% | -10.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.179% | -9.5% | 2328 |
| GME@2004-01-02 | GME | -0.132% | -7.0% | 2274 |
| STRP@2013-08-01 |  | -0.118% | -6.3% | 565 |
| NVAX@2004-01-02 | NVAX | -0.114% | -6.0% | 985 |
| ITCI@2014-01-31 | ITCI | -0.099% | -5.3% | 1595 |
| CWEI@2004-01-02 |  | -0.097% | -5.2% | 1340 |
| BLNK@2018-02-14 | BLNK | -0.092% | -4.9% | 336 |
| LCC@2005-09-27 | AAL | -0.091% | -4.8% | 2516 |
| SOLR@2008-07-24 |  | 0.089% | 4.7% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00513 | 193.5% | -0.9920% | -5.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00401 | 199.7% | -0.8003% | -4.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00422 | 172.2% | -0.7269% | -3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00343 | 168.1% | -0.5760% | -3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00544 | 97.6% | -0.5312% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00329 | 134.8% | -0.4435% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00135 | 295.4% | 0.3983% | 2.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00539 | 72.5% | -0.3908% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00256 | 151.2% | -0.3873% | -2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00413 | -92.8% | 0.3828% | 2.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.00 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **72,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
