# r2_sh60_ftd_persistence__spike_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control (the catalogue's doubt test): raw = -(fm_42 - the median of fs over the 42 dates), the spike part.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.08 |
| residual Sharpe after momentum and reversal | 0.53 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.25 |
| rank IC x 100 | 0.12 | 0.49 |
| IC t-stat | 1.47 | 3.37 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.24 |
| Sharpe, gross, best-net half-life | 0.45 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.53** | -0.07 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.28 | 0.30 | -0.05 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.03 | -0.39 | -0.10 | 0.23 | -0.69 | -0.15 | -0.04 | -0.07 | 0.11 | 0.15 | 0.20 | 0.31 | 0.15 | -0.26 | 0.64 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.28 | -0.58% | 0.81% | 6.5% |
| 2 | -0.23 | 0.30 | -0.40% | 0.67% | 5.3% |
| 5 | -0.12 | 0.34 | -0.22% | 0.57% | 4.6% |
| 10 | -0.02 | 0.39 | -0.04% | 0.50% | 3.9% |
| 20 | 0.08 | 0.43 | 0.15% | 0.42% | 3.3% |
| 40 | 0.14 | 0.45 | 0.29% | 0.36% | 2.9% |
| 60 | 0.16 | 0.45 | 0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.15 | 0.14 | 0.15 | 0.15 | 0.13 | 0.14 | 0.15 | 0.16 | 0.16 | 0.15 | 0.17 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.26 | 0.91 | 1.71 | 0.91 | 1.26 | 0.91 |
| 2013 | -0.09 | -0.43 | -0.82 | -0.79 | -1.64 | -0.43 | -0.82 |
| 2014 | 0.12 | 1.69 | 1.31 | 1.79 | 0.96 | 1.69 | 1.31 |
| 2015 | 0.16 | 1.37 | 1.00 | 0.91 | 0.15 | 1.37 | 1.00 |
| 2016 | 0.76 | 3.19 | 2.88 | 2.93 | 2.25 | 3.19 | 2.88 |
| 2017 | -0.01 | 0.73 | 0.38 | 1.04 | 0.30 | 0.73 | 0.38 |
| 2018 | -0.09 | -0.24 | -0.59 | 0.32 | -0.46 | -0.24 | -0.59 |
| 2019 | 0.16 | 0.87 | 0.50 | 0.74 | -0.05 | 0.87 | 0.50 |
| 2020 | -0.71 | -2.21 | -2.40 | -2.60 | -3.01 | -2.21 | -2.40 |
| 2021 | 0.55 | 1.20 | 0.98 | 0.18 | -0.32 | 1.20 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -4% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.92% against 0.93%).
- Against the market: long side 0.86% a year (Sharpe 0.77), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 8.74%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 295% | 2.74% | 0.96 | 0.36 |
| mid | -90% | -0.84% | -0.60 | 0.33 |
| high | -104% | -0.97% | -0.66 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.066% | -7.1% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.041% | 4.4% | 1911 |
| CD@2004-01-02 | CAR | -0.040% | -4.3% | 2517 |
| CNAC@2017-08-10 | DMTK | -0.039% | -4.2% | 213 |
| CTRN@2005-05-18 | CTRN | 0.037% | 4.0% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.035% | -3.8% | 1449 |
| SZI@2004-05-12 | XPO | -0.035% | -3.8% | 2370 |
| PTC@2004-01-02 | PAR | -0.032% | -3.4% | 442 |
| SQ@2015-11-19 | SQ | -0.032% | -3.4% | 1279 |
| GME@2004-01-02 | GME | 0.032% | 3.4% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00093 | 295.4% | 0.2753% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00143 | 171.6% | -0.2458% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00141 | 110.5% | -0.1554% | -1.7% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00316 | 45.1% | 0.1422% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00059 | 230.9% | 0.1368% | 1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00126 | 103.9% | 0.1313% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1261% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00149 | 83.0% | 0.1234% | 1.3% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.00273 | 42.4% | 0.1158% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00115 | 95.1% | -0.1089% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.56% against 0.48%).
- Against the market: long side 0.62% a year (Sharpe 0.59), short side -0.18% (Sharpe -0.21; positive = its names lagged the market); long share 141%. Raw: long 8.49%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 434% | 2.09% | 0.91 | 0.34 |
| mid | -148% | -0.71% | -0.65 | 0.33 |
| high | -186% | -0.90% | -0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.050% | -10.3% | 2517 |
| CD@2004-01-02 | CAR | -0.035% | -7.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.035% | -7.2% | 2328 |
| CTRN@2005-05-18 | CTRN | 0.032% | 6.6% | 2517 |
| PANL@2004-01-02 | OLED | -0.028% | -5.8% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.027% | -5.6% | 1449 |
| SPWRA@2008-09-30 | SPWR | -0.026% | -5.4% | 2331 |
| SQ@2015-11-19 | SQ | -0.026% | -5.3% | 1279 |
| GHQ@2008-03-20 | IRDM | -0.025% | -5.2% | 2517 |
| TASR@2004-01-02 | AXON | -0.025% | -5.1% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2926% | 6.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00132 | 146.0% | 0.1932% | 4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1732% | -3.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00250 | -60.0% | -0.1499% | -3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1384% | 2.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00193 | -61.9% | -0.1196% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1185% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1111% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1095% | 2.3% |  |
| 2021-02-04 | GME@2004-01-02 | GME | 0.00257 | -42.1% | -0.1081% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.13 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **71,647**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
