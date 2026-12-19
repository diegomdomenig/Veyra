# r2_pa60_ll_dimson_multilag__ctrl_sum3_mkt

Control: every b = 1, the industry and cluster aggregates' moves of t-1, t-2, t-3 summed, over sd; market + style.

Family PX-A, catalogue idea PA60; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 13% / -13% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.40% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 90% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.41 | -0.54 |
| residual Sharpe after momentum and reversal | 0.20 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.10 |
| rank IC x 100 | -0.24 | -0.42 |
| IC t-stat | -1.43 | -1.92 |
| P&L t-stat, gross, unsmoothed | -1.22 | -1.65 |
| Sharpe, gross, best-net half-life | 0.27 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.20** | 0.52 | -0.25 | 0.61 |
| unsmoothed (h0) | -0.41 | -0.01 | 0.03 | -0.45 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.26 | 0.05 | 0.07 | -0.04 | -0.09 | 0.60 | 0.24 | 0.28 | 0.16 | -0.34 | -0.37 | -0.28 | -0.24 | 0.22 | 0.52 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.26 | -0.41 | -10.86% | 9.25% | 73.4% |
| 2 | -1.92 | -0.20 | -6.67% | 5.71% | 45.3% |
| 5 | -1.18 | 0.05 | -4.11% | 4.02% | 31.9% |
| 10 | -0.83 | 0.08 | -2.94% | 2.97% | 23.6% |
| 20 | -0.52 | 0.13 | -1.93% | 2.15% | 17.1% |
| 40 | -0.25 | 0.20 | -1.00% | 1.56% | 12.4% |
| 60 | -0.11 | 0.27 | -0.43% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.19 | -0.17 | -0.05 | -0.07 | 0.02 | 0.30 | 0.18 | 0.09 | -0.01 | -0.12 | -0.01 | 0.20 | 0.16 | 0.18 | -0.09 | -0.11 | -0.28 | -0.14 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.69 | 0.09 | -0.70 | -6.06 | 0.69 | 0.09 |
| 2013 | -0.93 | 0.88 | 0.10 | -2.94 | -9.48 | 0.88 | 0.10 |
| 2014 | -0.36 | 0.52 | 0.08 | 0.25 | -3.78 | 0.52 | 0.08 |
| 2015 | -0.11 | 0.98 | 0.69 | 0.17 | -3.12 | 0.98 | 0.69 |
| 2016 | -0.20 | -0.19 | -0.77 | -0.51 | -3.87 | -0.19 | -0.77 |
| 2017 | 0.69 | -0.02 | -0.45 | 0.96 | -2.48 | -0.02 | -0.45 |
| 2018 | 0.22 | 0.32 | -0.19 | 0.25 | -3.35 | 0.32 | -0.19 |
| 2019 | -0.43 | -0.77 | -1.28 | -0.42 | -3.62 | -0.77 | -1.28 |
| 2020 | -1.06 | 0.75 | 0.57 | -1.86 | -3.28 | 0.75 | 0.57 |
| 2021 | 0.06 | -0.98 | -1.47 | 0.78 | -1.88 | -0.98 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -76% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.15% against 1.12%).
- Against the market: long side 0.72% a year (Sharpe 0.37), short side 0.40% (Sharpe 0.17; positive = its names lagged the market); long share 65%. Raw: long 8.59%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.36% | 0.30 | 0.31 |
| mid | 41% | 0.46% | 0.31 | 0.33 |
| high | 27% | 0.30% | 0.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.127% | -11.3% | 2010 |
| AMC@2013-12-18 | AMC | 0.044% | 3.9% | 1478 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 3.5% | 2327 |
| GME@2004-01-02 | GME | -0.037% | -3.3% | 2280 |
| PACB@2010-10-27 | PACB | -0.035% | -3.1% | 867 |
| MRNA@2018-12-07 | MRNA | -0.034% | -3.1% | 519 |
| ESV@2004-01-02 |  | 0.032% | 2.8% | 1634 |
| RCAP@2013-06-05 | RCAP | -0.031% | -2.8% | 247 |
| CVI@2007-10-23 | CVI | 0.029% | 2.6% | 2517 |
| TNDM@2013-11-14 | TNDM | -0.029% | -2.5% | 897 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00418 | 281.1% | -1.1759% | -10.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00133 | 168.1% | 0.2232% | 2.0% |  |
| 2019-08-13 | BE@2018-07-25 | BE | 0.00405 | -42.5% | -0.1720% | -1.5% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | -0.00490 | 33.4% | -0.1635% | -1.5% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | -0.00495 | -32.8% | 0.1626% | 1.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00235 | 61.6% | -0.1446% | -1.3% |  |
| 2020-03-16 | RDNT@2007-02-14 | RDNT | -0.00492 | -28.8% | 0.1415% | 1.3% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | -0.00358 | 39.4% | -0.1412% | -1.3% |  |
| 2019-06-14 | ARQL@2004-01-02 | ARQL | -0.00440 | 30.4% | -0.1335% | -1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00187 | 68.6% | -0.1283% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 24% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.36% against -1.37%).
- Against the market: long side -0.29% a year (Sharpe -0.16), short side -1.07% (Sharpe -0.59; positive = its names lagged the market); long share 22%. Raw: long 7.59%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.19% | -0.16 | 0.31 |
| mid | 47% | -0.64% | -0.56 | 0.32 |
| high | 39% | -0.54% | -0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.041% | -3.0% | 2273 |
| LAUR@2017-02-01 | LAUR | -0.027% | 2.0% | 792 |
| JWN@2004-01-02 | JWN | -0.024% | 1.8% | 2491 |
| LACO@2004-01-02 | GDEN | 0.024% | -1.7% | 579 |
| WDC@2004-01-02 | WDC | 0.024% | -1.7% | 2494 |
| WRLD@2004-01-02 | WRLD | -0.023% | 1.7% | 2489 |
| SM@2004-01-02 | SM | -0.023% | 1.7% | 2300 |
| BPFH@2004-01-02 |  | -0.022% | 1.6% | 2392 |
| MCS@2004-01-02 | MCS | 0.022% | -1.6% | 750 |
| HTI@2004-11-01 | HALO | 0.021% | -1.6% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2268% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1545% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00084 | 134.8% | 0.1128% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00066 | 151.2% | 0.0996% | -0.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00087 | 106.0% | 0.0922% | -0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00093 | 86.9% | 0.0807% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00079 | 99.8% | 0.0790% | -0.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00091 | 86.9% | -0.0788% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00092 | -84.5% | -0.0776% | 0.6% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00065 | 120.1% | -0.0775% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.16 | -0.38 |

## Trials

Trials in this window, every evaluation counted: **90,659**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
