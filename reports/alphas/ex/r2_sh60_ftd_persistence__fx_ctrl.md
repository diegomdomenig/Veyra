# r2_sh60_ftd_persistence__fx_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control: raw = -the largest fs over the 42 dates (the spike's size).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 12% / -17% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.06 |
| residual Sharpe after momentum and reversal | 0.58 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.26 |
| rank IC x 100 | 0.09 | 0.40 |
| IC t-stat | 1.17 | 3.07 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.17 |
| Sharpe, gross, best-net half-life | 0.48 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.58** | -0.07 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.25 | 0.27 | -0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.04 | -0.37 | -0.11 | 0.24 | -0.71 | -0.14 | -0.02 | -0.06 | 0.12 | 0.14 | 0.18 | 0.29 | 0.12 | -0.25 | 0.65 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.25 | -0.66% | 0.81% | 6.4% |
| 2 | -0.30 | 0.27 | -0.50% | 0.69% | 5.5% |
| 5 | -0.19 | 0.31 | -0.32% | 0.60% | 4.7% |
| 10 | -0.07 | 0.37 | -0.13% | 0.52% | 4.1% |
| 20 | 0.06 | 0.43 | 0.10% | 0.44% | 3.5% |
| 40 | 0.15 | 0.46 | 0.30% | 0.38% | 3.0% |
| 60 | 0.19 | 0.48 | 0.39% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.12 | 0.11 | 0.12 | 0.13 | 0.11 | 0.12 | 0.14 | 0.14 | 0.15 | 0.14 | 0.15 | 0.15 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.23 | 0.88 | 1.35 | 0.58 | 1.23 | 0.88 |
| 2013 | -0.18 | -0.59 | -1.00 | -1.04 | -1.94 | -0.59 | -1.00 |
| 2014 | 0.06 | 1.94 | 1.57 | 1.83 | 1.00 | 1.94 | 1.57 |
| 2015 | 0.06 | 1.38 | 1.00 | 0.67 | -0.12 | 1.38 | 1.00 |
| 2016 | 0.69 | 2.96 | 2.63 | 2.70 | 1.97 | 2.96 | 2.63 |
| 2017 | -0.03 | 0.73 | 0.38 | 0.95 | 0.18 | 0.73 | 0.38 |
| 2018 | 0.01 | 0.12 | -0.24 | 0.56 | -0.27 | 0.12 | -0.24 |
| 2019 | 0.17 | 1.03 | 0.65 | 0.83 | -0.01 | 1.03 | 0.65 |
| 2020 | -0.66 | -2.15 | -2.36 | -2.64 | -3.09 | -2.15 | -2.36 |
| 2021 | 0.53 | 1.07 | 0.85 | 0.23 | -0.29 | 1.07 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -20% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.96% against 0.99%).
- Against the market: long side 0.83% a year (Sharpe 0.74), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 8.71%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | 2.82% | 0.94 | 0.36 |
| mid | -79% | -0.79% | -0.52 | 0.33 |
| high | -104% | -1.04% | -0.71 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.062% | -6.2% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.047% | 4.7% | 1911 |
| CNAC@2017-08-10 | DMTK | -0.040% | -4.0% | 213 |
| CD@2004-01-02 | CAR | -0.038% | -3.8% | 2517 |
| SZI@2004-05-12 | XPO | -0.037% | -3.8% | 2370 |
| SEDG@2015-03-26 | SEDG | -0.037% | -3.7% | 1449 |
| CTRN@2005-05-18 | CTRN | 0.033% | 3.3% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.032% | -3.2% | 610 |
| PBYI@2012-10-19 | PBYI | 0.032% | 3.2% | 1951 |
| CDIS@2004-01-02 | HLX | -0.032% | -3.2% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3325% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00150 | 171.6% | -0.2575% | -2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2136% | 2.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00151 | 110.5% | -0.1669% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 130.4% | 0.1534% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1443% | 1.5% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00309 | 45.1% | 0.1391% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00150 | 83.0% | 0.1242% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1242% | 1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00110 | 101.1% | 0.1111% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -55% of the gross P&L (11% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.44% against 0.40%).
- Against the market: long side 0.55% a year (Sharpe 0.54), short side -0.20% (Sharpe -0.24; positive = its names lagged the market); long share 155%. Raw: long 8.43%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 487% | 1.93% | 0.86 | 0.34 |
| mid | -167% | -0.66% | -0.59 | 0.33 |
| high | -219% | -0.87% | -0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.046% | -11.6% | 2517 |
| CD@2004-01-02 | CAR | -0.035% | -8.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.034% | -8.5% | 2328 |
| GHQ@2008-03-20 | IRDM | -0.029% | -7.4% | 2517 |
| CDIS@2004-01-02 | HLX | -0.028% | -7.1% | 1968 |
| CTRN@2005-05-18 | CTRN | 0.027% | 6.9% | 2517 |
| PANL@2004-01-02 | OLED | -0.027% | -6.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.025% | -6.3% | 2331 |
| UNT@2004-01-02 | UNT | -0.025% | -6.3% | 1929 |
| SEDG@2015-03-26 | SEDG | -0.025% | -6.2% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00104 | 295.4% | 0.3069% | 7.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00129 | 146.0% | 0.1879% | 4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1617% | -4.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00132 | 119.6% | 0.1580% | 4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 130.4% | 0.1279% | 3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1185% | 3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1143% | 2.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00184 | -61.9% | -0.1137% | -2.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1048% | -2.6% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00142 | -69.3% | -0.0987% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **71,759**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
