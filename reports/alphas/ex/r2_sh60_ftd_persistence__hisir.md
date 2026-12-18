# r2_sh60_ftd_persistence__hisir

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; traded among names with short interest over shares at or above the day's median only (latest FINRA report known at t; 2018 on, no position before; catalogue: stronger where sir is high).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2720% / 15% / 702% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 1.5% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.29 |
| residual Sharpe after momentum and reversal | -0.02 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.04 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 0.79 | 1.09 |
| P&L t-stat, gross, unsmoothed | -1.10 | -0.80 |
| Sharpe, gross, best-net half-life | -0.02 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **-0.02** | -0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | -0.37 | -0.42 | -0.03 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.05 | -0.35 | 0.05 | 0.10 | -0.45 | -0.10 | -0.09 | 0.00 | 0.10 | 0.01 | 0.12 | 0.17 | 0.11 | -0.11 | 0.33 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.37 | -1.09% | 0.39% | 3.1% |
| 2 | -0.62 | -0.37 | -1.03% | 0.32% | 2.5% |
| 5 | -0.58 | -0.36 | -0.98% | 0.28% | 2.2% |
| 10 | -0.48 | -0.29 | -0.85% | 0.24% | 1.9% |
| 20 | -0.34 | -0.17 | -0.63% | 0.21% | 1.7% |
| 40 | -0.21 | -0.06 | -0.42% | 0.19% | 1.5% |
| 60 | -0.16 | -0.02 | -0.33% | 0.18% | 1.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.09 | 0.08 | 0.09 | 0.08 | 0.08 | 0.09 | 0.06 | 0.06 | 0.04 | 0.04 | -0.02 | 0.02 | -0.00 | 0.03 | 0.05 | 0.06 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.14 | -0.12 | -0.46 | 0.57 | -0.10 | -0.12 | -0.46 |
| 2019 | -0.00 | 0.66 | 0.36 | 0.31 | -0.31 | 0.66 | 0.36 |
| 2020 | -0.24 | -1.78 | -2.01 | -2.30 | -2.72 | -1.78 | -2.01 |
| 2021 | 0.41 | 1.02 | 0.86 | -0.13 | -0.51 | 1.02 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: 2720% of the gross P&L (15% of the absolute contributions); top 10 names: 702%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against -0.05%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -0.07% (Sharpe -0.03; positive = its names lagged the market); long share -48%. Raw: long 3.27%, short -3.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1238% | 0.59% | 0.32 | 0.14 |
| mid | -285% | 0.14% | 0.13 | 0.16 |
| high | 1623% | -0.78% | -0.56 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTC@2004-01-02 | PAR | -0.066% | 137.8% | 442 |
| TSLA@2010-06-29 | TSLA | -0.063% | 132.5% | 1000 |
| TTD@2016-09-21 | TTD | -0.056% | 117.3% | 1000 |
| CYRX@2015-07-24 | CYRX | -0.052% | 108.5% | 588 |
| ALLK@2018-07-19 | ALLK | -0.051% | 106.3% | 610 |
| SPWRA@2008-09-30 | SPWR | -0.050% | 105.3% | 960 |
| ESPR@2013-06-26 | ESPR | 0.050% | -104.2% | 1000 |
| NTLA@2016-05-06 | NTLA | -0.050% | 103.8% | 1000 |
| EOLS@2018-02-08 | EOLS | 0.048% | -100.9% | 274 |
| RUBI@2014-04-02 | MGNI | -0.046% | 96.0% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00279 | 171.6% | -0.4783% | 100.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00137 | 230.9% | 0.3163% | -66.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00282 | 110.5% | -0.3111% | 65.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00146 | 193.5% | -0.2833% | 59.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00331 | 74.3% | 0.2460% | -51.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00175 | 130.4% | 0.2281% | -47.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00314 | 72.5% | -0.2276% | 47.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00225 | 101.1% | 0.2275% | -47.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00263 | 85.8% | -0.2254% | 47.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00151 | 130.0% | -0.1960% | 41.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 228% of the gross P&L (11% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.45% against -0.61%).
- Against the market: long side -0.16% a year (Sharpe -0.09), short side -0.45% (Sharpe -0.20; positive = its names lagged the market); long share 26%. Raw: long 3.08%, short -3.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | 0.31% | 0.21 | 0.13 |
| mid | 21% | -0.13% | -0.15 | 0.16 |
| high | 130% | -0.79% | -0.67 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.056% | 9.3% | 903 |
| CWH@2016-10-07 | CWH | -0.054% | 8.9% | 939 |
| NVAX@2004-01-02 | NVAX | -0.049% | 8.1% | 464 |
| PLT@2004-01-02 | POLY | -0.049% | 8.0% | 843 |
| SPWRA@2008-09-30 | SPWR | -0.046% | 7.6% | 960 |
| PTC@2004-01-02 | PAR | -0.046% | 7.5% | 442 |
| NTLA@2016-05-06 | NTLA | -0.044% | 7.2% | 1000 |
| TSLA@2010-06-29 | TSLA | -0.043% | 7.1% | 954 |
| ITCI@2014-01-31 | ITCI | -0.041% | 6.7% | 1000 |
| VNE@2018-07-02 | VNE | -0.038% | 6.2% | 632 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00254 | 193.5% | -0.4920% | 8.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 230.9% | 0.2948% | -4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00171 | 171.6% | -0.2932% | 4.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00167 | 130.0% | -0.2172% | 3.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00177 | 110.5% | -0.1955% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00122 | 146.0% | 0.1781% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 130.4% | 0.1686% | -2.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00170 | 95.1% | -0.1618% | 2.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00133 | 121.7% | 0.1617% | -2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1595% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.14 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **72,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
