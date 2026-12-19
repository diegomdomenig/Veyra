# r2_ps34_cvwap_run__rng

Main with c replaced by the range-normalised ln(close/VWAP) / ln(high/low), industry-relative.

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.98 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.25 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / -7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 11.8% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.58% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.85 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.20 | 0.85 |
| residual Sharpe after momentum and reversal | 0.98 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.88 |
| rank IC x 100 | -0.06 | -0.09 |
| IC t-stat | -0.55 | -0.70 |
| P&L t-stat, gross, unsmoothed | 2.73 | 2.13 |
| Sharpe, gross, best-net half-life | 0.68 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.10 |
| best-net half-life | 20 | 60 |
| style R² | 0.46 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.21 | **0.98** | -0.04 | 0.40 | 0.52 |
| unsmoothed (h0) | 1.20 | 0.95 | -0.03 | 0.41 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.25 | 0.02 | -0.11 | 0.03 | 0.29 | -0.38 | -0.42 | -0.20 | -0.21 | 0.20 | 0.27 | 0.22 | 0.22 | -0.10 | 0.46 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.68 | 1.20 | -5.79% | 8.11% | 64.4% |
| 2 | -0.92 | 1.21 | -1.92% | 4.17% | 33.1% |
| 5 | -0.38 | 1.11 | -0.79% | 2.85% | 22.6% |
| 10 | -0.14 | 0.95 | -0.30% | 2.07% | 16.4% |
| 20 | -0.09 | 0.68 | -0.20% | 1.48% | 11.8% |
| 40 | -0.10 | 0.45 | -0.24% | 1.08% | 8.6% |
| 60 | -0.12 | 0.34 | -0.30% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.02 | -0.02 | -0.10 | -0.05 | -0.04 | -0.10 | -0.03 | -0.06 | 0.02 | 0.13 | 0.06 | 0.03 | 0.00 | 0.04 | -0.03 | -0.09 | -0.12 | -0.18 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.37 | -2.88 | 1.46 | -4.68 | 1.47 | 0.42 |
| 2013 | -0.11 | 1.75 | -2.34 | 1.97 | -5.72 | 0.81 | -0.50 |
| 2014 | -0.13 | 1.25 | -1.76 | 0.14 | -5.77 | 0.58 | -0.60 |
| 2015 | 0.38 | 1.82 | -0.77 | 2.44 | -2.70 | -0.75 | -1.49 |
| 2016 | -0.44 | -0.46 | -3.30 | 0.15 | -4.94 | -0.08 | -1.20 |
| 2017 | -0.01 | 0.62 | -2.53 | 0.73 | -5.83 | 0.61 | -0.32 |
| 2018 | -0.15 | -0.71 | -4.18 | 0.18 | -6.30 | -0.81 | -1.69 |
| 2019 | -0.26 | 1.53 | -1.41 | 0.08 | -5.91 | 1.67 | 0.82 |
| 2020 | 0.46 | 2.23 | 1.21 | 2.60 | 0.86 | 1.16 | 0.72 |
| 2021 | -0.29 | 2.43 | 0.61 | 1.28 | -2.04 | 1.84 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.21

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.52% against 2.50%).
- Against the market: long side 1.51% a year (Sharpe 1.36), short side 1.00% (Sharpe 0.91; positive = its names lagged the market); long share 60%. Raw: long 9.38%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.49% | 0.46 | 0.34 |
| mid | 38% | 0.95% | 0.96 | 0.34 |
| high | 43% | 1.06% | 1.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.060% | -2.4% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.048% | -1.9% | 1951 |
| CZR@2012-02-08 |  | -0.042% | -1.7% | 1823 |
| AXSM@2015-11-19 | AXSM | -0.033% | -1.3% | 695 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.1% | 2331 |
| ONCE@2015-01-30 |  | -0.028% | -1.1% | 982 |
| PCR@2004-01-02 | TPC | 0.026% | 1.0% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.025% | -1.0% | 2517 |
| CNST@2018-07-19 |  | 0.025% | 1.0% | 391 |
| CVI@2007-10-23 | CVI | -0.025% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00097 | 295.4% | -0.2867% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00133 | 199.7% | -0.2666% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00136 | 171.6% | 0.2327% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00140 | 120.1% | -0.1684% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1654% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00149 | 109.7% | 0.1635% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00119 | 121.7% | -0.1442% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1295% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00055 | 230.9% | 0.1267% | 0.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00124 | 101.1% | 0.1251% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.20

- Top 1% of name-days: 76% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.57% against 2.58%).
- Against the market: long side 1.39% a year (Sharpe 1.22), short side 1.19% (Sharpe 1.05; positive = its names lagged the market); long share 54%. Raw: long 9.27%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.48% | 0.47 | 0.34 |
| mid | 42% | 1.09% | 1.07 | 0.34 |
| high | 39% | 1.01% | 1.00 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.046% | -1.8% | 2327 |
| PCR@2004-01-02 | TPC | 0.034% | 1.3% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.032% | -1.2% | 1951 |
| CZR@2012-02-08 |  | -0.032% | -1.2% | 1819 |
| CVM@2004-01-02 | CVM | 0.029% | 1.1% | 588 |
| SFIX@2017-11-17 | SFIX | 0.025% | 1.0% | 796 |
| HOLI@2008-08-01 | HOLI | 0.024% | 0.9% | 2390 |
| LAZ@2005-05-05 | LAZ | 0.024% | 0.9% | 2517 |
| BAS@2005-12-09 | BAS | 0.023% | 0.9% | 1383 |
| APPY@2007-08-28 | RIOT | -0.023% | -0.9% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00076 | 295.4% | -0.2242% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00089 | 199.7% | -0.1786% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1765% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1696% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1625% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00054 | 281.1% | -0.1526% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00106 | 120.1% | -0.1277% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1220% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00127 | 95.2% | -0.1211% | -0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00068 | 168.1% | 0.1146% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | 0.07 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **81,181**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
