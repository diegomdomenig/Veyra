# r2_sh60_ftd_persistence__med

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; raw = -median of fs over the 42 dates (catalogue variant: it ignores spikes too).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -131% / 14% / -55% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.07 |
| residual Sharpe after momentum and reversal | 0.37 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.26 |
| rank IC x 100 | 0.17 | 0.38 |
| IC t-stat | 2.00 | 3.15 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.22 |
| Sharpe, gross, best-net half-life | 0.41 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.37** | -0.03 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.03 | -0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.41 | 0.06 | 0.07 | -0.54 | -0.06 | -0.11 | 0.06 | 0.18 | 0.03 | 0.16 | 0.29 | 0.17 | -0.13 | 0.47 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.10 | -0.81% | 0.75% | 6.0% |
| 2 | -0.32 | 0.13 | -0.62% | 0.63% | 5.0% |
| 5 | -0.21 | 0.18 | -0.42% | 0.54% | 4.3% |
| 10 | -0.10 | 0.25 | -0.19% | 0.46% | 3.7% |
| 20 | 0.01 | 0.32 | 0.03% | 0.40% | 3.2% |
| 40 | 0.10 | 0.38 | 0.22% | 0.35% | 2.8% |
| 60 | 0.14 | 0.41 | 0.31% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.18 | 0.17 | 0.18 | 0.19 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.21 | 0.21 | 0.20 | 0.21 | 0.20 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.08 | 0.73 | 1.10 | 0.38 | 1.08 | 0.73 |
| 2013 | 0.04 | 0.02 | -0.35 | 0.12 | -0.66 | 0.02 | -0.35 |
| 2014 | 0.16 | 1.86 | 1.51 | 1.33 | 0.63 | 1.86 | 1.51 |
| 2015 | -0.19 | -0.42 | -0.78 | -1.76 | -2.46 | -0.42 | -0.78 |
| 2016 | 0.36 | 2.18 | 1.89 | 1.83 | 1.28 | 2.18 | 1.89 |
| 2017 | 0.40 | 1.15 | 0.84 | 0.99 | 0.38 | 1.15 | 0.84 |
| 2018 | -0.08 | -0.25 | -0.59 | 0.32 | -0.40 | -0.25 | -0.59 |
| 2019 | 0.30 | 0.30 | -0.02 | 1.01 | 0.39 | 0.30 | -0.02 |
| 2020 | -0.04 | -1.59 | -1.84 | -2.02 | -2.42 | -1.59 | -1.84 |
| 2021 | 0.41 | 0.89 | 0.73 | 0.00 | -0.33 | 0.89 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -131% of the gross P&L (14% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.07% against 0.89%).
- Against the market: long side 0.73% a year (Sharpe 0.66), short side 0.15% (Sharpe 0.08; positive = its names lagged the market); long share 83%. Raw: long 8.60%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 192% | 1.72% | 0.99 | 0.35 |
| mid | -12% | -0.11% | -0.09 | 0.33 |
| high | -79% | -0.71% | -0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.085% | -9.5% | 2517 |
| PTC@2004-01-02 | PAR | -0.050% | -5.5% | 442 |
| SPWRA@2008-09-30 | SPWR | -0.049% | -5.5% | 2331 |
| MAXR@2017-10-10 | MAXR | -0.047% | -5.3% | 632 |
| Z@2011-07-20 | Z | -0.045% | -5.1% | 2391 |
| ALLK@2018-07-19 | ALLK | -0.044% | -4.9% | 610 |
| AMD@2004-01-02 | AMD | -0.044% | -4.9% | 1532 |
| RUBI@2014-04-02 | MGNI | -0.043% | -4.9% | 944 |
| TRUP@2014-07-18 | TRUP | -0.043% | -4.8% | 946 |
| VNCE@2013-11-22 | VNCE | -0.042% | -4.7% | 188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00212 | 171.6% | -0.3646% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2728% | 3.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00227 | 110.5% | -0.2508% | -2.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00153 | 124.5% | -0.1903% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00113 | 168.1% | -0.1901% | -2.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00233 | -75.9% | 0.1771% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1767% | 2.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00231 | 72.5% | -0.1673% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1533% | -1.7% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | -0.00260 | 55.4% | -0.1441% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -614% of the gross P&L (13% of the absolute contributions); top 10 names: -141%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.42% against 0.20%).
- Against the market: long side 0.41% a year (Sharpe 0.40), short side -0.23% (Sharpe -0.14; positive = its names lagged the market); long share 223%. Raw: long 8.28%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 792% | 1.57% | 1.00 | 0.33 |
| mid | -199% | -0.39% | -0.34 | 0.33 |
| high | -493% | -0.98% | -0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.069% | -35.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.055% | -27.9% | 2328 |
| CRC@2014-12-01 | CRC | 0.043% | 21.5% | 943 |
| RUBI@2014-04-02 | MGNI | -0.041% | -20.7% | 944 |
| Z@2011-07-20 | Z | -0.041% | -20.5% | 2391 |
| RUN@2015-08-05 | RUN | -0.040% | -20.4% | 1300 |
| CD@2004-01-02 | CAR | -0.038% | -19.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.037% | -18.9% | 2331 |
| BBBY@2004-01-02 | BBBY | -0.036% | -18.3% | 2496 |
| RLGY@2012-10-11 | RLGY | 0.036% | 18.3% | 1722 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00160 | 171.6% | -0.2749% | -13.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00210 | 124.5% | -0.2610% | -13.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1912% | -9.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00168 | 110.5% | -0.1855% | -9.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1585% | -8.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1519% | -7.7% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00201 | 73.1% | 0.1472% | 7.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00199 | 69.6% | -0.1383% | -7.0% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | -0.00293 | -46.6% | 0.1363% | 6.9% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | -0.00219 | 58.6% | -0.1284% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.15 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **71,325**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
