# r2_sh60_ftd_persistence__n126_hivol_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, names with above-median volatility only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.76 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 25% / -35% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.57 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 2.48% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 2.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.52 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.70 | 0.49 |
| residual Sharpe after momentum and reversal | 0.76 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.69 |
| rank IC x 100 | -0.19 | 0.09 |
| IC t-stat | -1.57 | 0.77 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.32 |
| Sharpe, gross, best-net half-life | 0.80 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.41 |
| best-net half-life | 60 | 40 |
| style R² | 0.39 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.76** | 0.02 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.62 | 0.03 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.32 | 0.03 | 0.14 | -0.52 | -0.01 | -0.09 | 0.10 | 0.16 | -0.02 | 0.07 | 0.20 | 0.04 | -0.07 | 0.39 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.70 | 1.46% | 1.38% | 10.9% |
| 2 | 0.44 | 0.74 | 1.92% | 1.05% | 8.3% |
| 5 | 0.50 | 0.76 | 2.13% | 0.83% | 6.6% |
| 10 | 0.55 | 0.77 | 2.26% | 0.66% | 5.3% |
| 20 | 0.59 | 0.79 | 2.41% | 0.55% | 4.3% |
| 40 | 0.61 | 0.79 | 2.45% | 0.49% | 3.9% |
| 60 | 0.62 | 0.80 | 2.48% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.18 | -0.20 | -0.16 | -0.14 | -0.15 | -0.12 | -0.11 | -0.12 | -0.10 | -0.10 | -0.13 | -0.13 | -0.12 | -0.13 | -0.13 | -0.14 | -0.13 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 1.41 | 1.21 | 1.62 | 1.18 | 1.41 | 1.21 |
| 2013 | -0.44 | 0.28 | 0.07 | 0.64 | 0.21 | 0.28 | 0.07 |
| 2014 | 0.00 | 3.22 | 3.00 | 3.78 | 3.28 | 3.22 | 3.00 |
| 2015 | -0.44 | 2.37 | 2.13 | 1.99 | 1.51 | 2.37 | 2.13 |
| 2016 | 0.53 | 1.86 | 1.63 | 1.69 | 1.22 | 1.86 | 1.63 |
| 2017 | -0.31 | 0.34 | 0.12 | -0.21 | -0.69 | 0.34 | 0.12 |
| 2018 | -0.08 | 0.75 | 0.53 | 1.20 | 0.72 | 0.75 | 0.53 |
| 2019 | -0.24 | 0.54 | 0.32 | 0.63 | 0.23 | 0.54 | 0.32 |
| 2020 | -0.28 | -1.05 | -1.23 | -1.28 | -1.58 | -1.05 | -1.23 |
| 2021 | -0.38 | 0.44 | 0.33 | 0.05 | -0.16 | 0.44 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: -43% of the gross P&L (25% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.38% against 3.20%).
- Against the market: long side 0.72% a year (Sharpe 0.22), short side 2.50% (Sharpe 0.48; positive = its names lagged the market); long share 22%. Raw: long 8.57%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 3.19% | 1.00 | 0.39 |
| mid | 39% | 1.26% | 0.60 | 0.36 |
| high | -39% | -1.25% | -0.46 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.298% | -9.3% | 2501 |
| AVII@2004-01-02 | SRPT | -0.177% | -5.5% | 2328 |
| STRP@2013-08-01 |  | -0.172% | -5.4% | 565 |
| X@2004-01-02 | X | -0.167% | -5.2% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.163% | -5.1% | 985 |
| CVM@2004-01-02 | CVM | -0.130% | -4.1% | 588 |
| Z@2011-07-20 | Z | -0.128% | -4.0% | 2391 |
| EOLS@2018-02-08 | EOLS | 0.125% | 3.9% | 274 |
| GPRO@2014-06-26 | GPRO | 0.124% | 3.9% | 1244 |
| BLNK@2018-02-14 | BLNK | -0.123% | -3.8% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00643 | 199.7% | -1.2837% | -4.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00518 | 168.1% | -0.8713% | -2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00219 | 281.1% | 0.6147% | 1.9% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00818 | 72.5% | -0.5931% | -1.9% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00926 | 56.7% | -0.5256% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00639 | -81.2% | 0.5188% | 1.6% | yes |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.00918 | 55.9% | -0.5128% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00171 | 295.4% | 0.5061% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00295 | 151.2% | -0.4454% | -1.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00687 | -62.9% | 0.4320% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -137% of the gross P&L (21% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.52% against 3.09%).
- Against the market: long side 0.84% a year (Sharpe 0.22), short side 2.25% (Sharpe 0.38; positive = its names lagged the market); long share 27%. Raw: long 8.70%, short -5.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 3.42% | 1.05 | 0.37 |
| mid | 34% | 1.04% | 0.46 | 0.37 |
| high | -45% | -1.38% | -0.46 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.277% | -9.0% | 2489 |
| AVII@2004-01-02 | SRPT | -0.223% | -7.2% | 2185 |
| GME@2004-01-02 | GME | -0.177% | -5.7% | 2176 |
| NVAX@2004-01-02 | NVAX | -0.160% | -5.2% | 985 |
| IPOA@2017-09-29 | SPCE | -0.147% | -4.8% | 545 |
| ITCI@2014-01-31 | ITCI | -0.134% | -4.3% | 1533 |
| CVM@2004-01-02 | CVM | -0.132% | -4.3% | 588 |
| CWEI@2004-01-02 |  | -0.127% | -4.1% | 1321 |
| ZGNX@2010-11-23 | ZGNX | -0.127% | -4.1% | 1535 |
| BLNK@2018-02-14 | BLNK | -0.120% | -3.9% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00799 | 193.5% | -1.5463% | -5.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00685 | 172.2% | -1.1792% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00571 | 199.7% | -1.1405% | -3.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00828 | 97.6% | -0.8084% | -2.6% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00904 | 72.5% | -0.6556% | -2.1% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00771 | -78.8% | 0.6079% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00204 | 295.4% | 0.6041% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00427 | 134.8% | -0.5751% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00186 | 281.1% | 0.5230% | 1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00570 | -87.3% | 0.4978% | 1.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.03 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **72,991**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
