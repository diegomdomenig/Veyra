# r2_nw19_news_day_momentum__ctrl_jump

Control (information discreteness, no news input): z(sum of ar over days with |z| < 1.5) - z(sum over days with |z| >= 1.5), main's names.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.69 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -153% / 16% / -19% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 2.72 |
| IC t-stat (Newey-West, 10 lags) | 8.81 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 8.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 1.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.67 |
| residual Sharpe after momentum and reversal | 0.69 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.90 |
| rank IC x 100 | 0.73 | 0.89 |
| IC t-stat | 8.81 | 9.22 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.96 |
| Sharpe, gross, best-net half-life | 0.72 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.43 |
| best-net half-life | 20 | 20 |
| style R² | 0.25 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.69** | 0.13 | -0.00 | 0.05 |
| unsmoothed (h0) | 0.74 | 0.66 | 0.13 | 0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.09 | -0.22 | 0.07 | 0.02 | -0.22 | 0.16 | 0.01 | 0.27 | 0.15 | -0.14 | -0.07 | 0.13 | 0.02 | 0.17 | 0.25 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.74 | 0.46% | 1.23% | 9.7% |
| 2 | 0.41 | 0.76 | 1.09% | 0.66% | 5.2% |
| 5 | 0.41 | 0.70 | 1.07% | 0.52% | 4.1% |
| 10 | 0.39 | 0.65 | 1.01% | 0.44% | 3.5% |
| 20 | 0.46 | 0.72 | 1.18% | 0.39% | 3.1% |
| 40 | 0.37 | 0.61 | 0.93% | 0.36% | 2.9% |
| 60 | 0.34 | 0.58 | 0.84% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.75 | 0.74 | 0.76 | 0.75 | 0.75 | 0.76 | 0.76 | 0.76 | 0.75 | 0.74 | 0.74 | 0.75 | 0.76 | 0.77 | 0.77 | 0.77 | 0.77 | 0.77 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -0.25 | -0.77 | -0.24 | -1.10 | 0.15 | -0.22 |
| 2013 | 0.16 | 0.38 | -0.16 | 0.18 | -0.73 | 0.30 | -0.05 |
| 2014 | 0.44 | -0.14 | -0.58 | -0.21 | -0.96 | 0.11 | -0.21 |
| 2015 | 0.79 | 2.66 | 2.23 | 2.71 | 2.01 | 2.67 | 2.36 |
| 2016 | 0.64 | 0.08 | -0.30 | -0.03 | -0.63 | -0.30 | -0.59 |
| 2017 | 1.06 | 1.70 | 1.25 | 1.75 | 1.01 | 1.66 | 1.31 |
| 2018 | 1.27 | 2.63 | 2.24 | 2.58 | 1.95 | 2.63 | 2.35 |
| 2019 | 0.28 | -0.18 | -0.59 | -0.08 | -0.75 | -0.59 | -0.89 |
| 2020 | 1.16 | 1.06 | 0.78 | 1.08 | 0.63 | 1.03 | 0.81 |
| 2021 | 1.15 | 0.30 | 0.11 | 0.26 | -0.03 | 0.25 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: -153% of the gross P&L (16% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.46% against 2.00%).
- Against the market: long side 0.82% a year (Sharpe 0.33), short side 1.13% (Sharpe 0.38; positive = its names lagged the market); long share 42%. Raw: long 8.69%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.67% | 0.59 | 0.16 |
| mid | 59% | 1.18% | 0.85 | 0.33 |
| high | 7% | 0.15% | 0.09 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.156% | -7.8% | 2285 |
| AVII@2004-01-02 | SRPT | -0.099% | -5.0% | 2328 |
| CLVS@2011-11-16 | CLVS | 0.094% | 4.7% | 1903 |
| OSTK@2004-01-02 | OSTK | 0.090% | 4.5% | 2024 |
| ARRY@2004-01-02 |  | -0.084% | -4.2% | 979 |
| W@2014-10-02 | W | 0.079% | 3.9% | 1574 |
| CVNA@2017-04-28 | CVNA | -0.077% | -3.9% | 903 |
| AMD@2004-01-02 | AMD | -0.077% | -3.8% | 1532 |
| MNK@2013-07-01 | MNK | -0.075% | -3.8% | 1302 |
| AMC@2013-12-18 | AMC | -0.072% | -3.6% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00292 | 168.1% | -0.4903% | -2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00146 | 281.1% | -0.4113% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00234 | 170.8% | 0.4003% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00197 | 172.2% | -0.3395% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00249 | 134.8% | -0.3356% | -1.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00400 | 82.0% | 0.3281% | 1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00317 | 101.1% | -0.3207% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00329 | 95.2% | -0.3129% | -1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00347 | 87.3% | -0.3033% | -1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00259 | 109.7% | -0.2843% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: -159% of the gross P&L (16% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.40% against 1.94%).
- Against the market: long side 0.78% a year (Sharpe 0.31), short side 1.11% (Sharpe 0.37; positive = its names lagged the market); long share 41%. Raw: long 8.64%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.66% | 0.59 | 0.16 |
| mid | 59% | 1.15% | 0.83 | 0.33 |
| high | 6% | 0.12% | 0.07 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.160% | -8.2% | 2285 |
| AVII@2004-01-02 | SRPT | -0.102% | -5.2% | 2328 |
| CLVS@2011-11-16 | CLVS | 0.099% | 5.1% | 1896 |
| OSTK@2004-01-02 | OSTK | 0.092% | 4.7% | 2004 |
| ARRY@2004-01-02 |  | -0.083% | -4.3% | 970 |
| W@2014-10-02 | W | 0.076% | 3.9% | 1574 |
| MNK@2013-07-01 | MNK | -0.075% | -3.8% | 1302 |
| CVNA@2017-04-28 | CVNA | -0.075% | -3.8% | 903 |
| AMD@2004-01-02 | AMD | -0.072% | -3.7% | 1532 |
| AMC@2013-12-18 | AMC | -0.070% | -3.6% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00288 | 168.1% | -0.4835% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00304 | 134.8% | -0.4094% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00134 | 281.1% | -0.3767% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00219 | 170.8% | 0.3737% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00190 | 172.2% | -0.3271% | -1.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00399 | 82.0% | 0.3271% | 1.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00363 | 87.3% | -0.3173% | -1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00309 | 101.1% | -0.3119% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00326 | 95.2% | -0.3103% | -1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00294 | 103.9% | -0.3055% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.13 | 0.84 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **71,395**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
