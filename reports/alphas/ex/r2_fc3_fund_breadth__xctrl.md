# r2_fc3_fund_breadth__xctrl

The main score minus its cross-sectional fit on the ranks of EPS SUE, revenue SUE and NI ttm / assets: breadth beyond the headline surprise and level.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.51 |
| residual Sharpe after momentum and reversal | 0.39 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.57 |
| rank IC x 100 | 0.35 | 0.42 |
| IC t-stat | 4.91 | 5.35 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.57 |
| Sharpe, gross, best-net half-life | 0.20 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.39** | 0.09 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.46 | 0.39 | 0.09 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.14 | 0.02 | 0.01 | -0.17 | 0.20 | 0.03 | -0.09 | 0.15 | 0.01 | 0.01 | 0.11 | 0.09 | 0.10 | 0.16 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.46 | -0.36% | 0.72% | 5.7% |
| 2 | -0.25 | 0.34 | -0.33% | 0.53% | 4.2% |
| 5 | -0.26 | 0.27 | -0.35% | 0.47% | 3.7% |
| 10 | -0.27 | 0.23 | -0.36% | 0.42% | 3.4% |
| 20 | -0.28 | 0.18 | -0.38% | 0.38% | 3.0% |
| 40 | -0.23 | 0.19 | -0.32% | 0.34% | 2.7% |
| 60 | -0.20 | 0.20 | -0.28% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.31 | 0.30 | 0.29 | 0.29 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.80 | 1.06 | 1.80 | 1.06 | 0.74 | 0.33 |
| 2013 | 0.22 | 0.21 | -0.76 | 0.21 | -0.76 | 0.20 | -0.28 |
| 2014 | 0.44 | 1.16 | 0.29 | 1.16 | 0.29 | 0.58 | 0.12 |
| 2015 | 0.51 | 0.71 | -0.06 | 0.71 | -0.06 | 0.41 | -0.04 |
| 2016 | 0.31 | -0.78 | -1.53 | -0.78 | -1.53 | -0.61 | -1.03 |
| 2017 | 1.06 | 2.92 | 2.18 | 2.92 | 2.18 | 2.24 | 1.87 |
| 2018 | 0.28 | 0.06 | -0.66 | 0.06 | -0.66 | -0.26 | -0.67 |
| 2019 | -0.24 | -0.07 | -0.93 | -0.07 | -0.93 | -1.62 | -2.09 |
| 2020 | -0.21 | -2.50 | -3.24 | -2.50 | -3.24 | -2.58 | -3.00 |
| 2021 | 0.42 | 1.42 | 0.90 | 1.42 | 0.90 | 2.17 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -88% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.65% against 0.62%).
- Against the market: long side 0.63% a year (Sharpe 0.59), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 105%. Raw: long 8.51%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.23% | 0.29 | 0.32 |
| mid | 29% | 0.18% | 0.23 | 0.33 |
| high | 34% | 0.21% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.065% | 10.5% | 985 |
| GME@2004-01-02 | GME | -0.037% | -6.1% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.035% | -5.7% | 2517 |
| SM@2004-01-02 | SM | -0.032% | -5.2% | 2307 |
| TROX@2012-06-18 | TROX | 0.030% | 4.9% | 1658 |
| REGN@2004-01-02 | REGN | -0.030% | -4.9% | 2517 |
| CLF@2004-01-02 | CLF | -0.029% | -4.8% | 2223 |
| FIZ@2004-01-02 | FIZZ | 0.029% | 4.7% | 1471 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 4.5% | 2331 |
| MARA@2014-07-28 | MARA | -0.028% | -4.5% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00148 | 172.2% | 0.2543% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1907% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1352% | 2.2% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00165 | 74.6% | 0.1227% | 2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1220% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00083 | 134.8% | -0.1121% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00121 | -92.8% | 0.1120% | 1.8% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00106 | 103.9% | -0.1103% | -1.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00118 | 92.8% | -0.1091% | -1.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00126 | 84.2% | -0.1063% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.31 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **20,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
