# r2_fc3_fund_breadth__xctrl

The main score minus its cross-sectional fit on the ranks of EPS SUE, revenue SUE and NI ttm / assets: breadth beyond the headline surprise and level.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 5.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.54 |
| residual Sharpe after momentum and reversal | 0.42 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.60 |
| rank IC x 100 | 0.35 | 0.42 |
| IC t-stat | 5.01 | 5.44 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.66 |
| Sharpe, gross, best-net half-life | 0.22 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.42** | 0.09 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.50 | 0.42 | 0.09 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.13 | 0.03 | 0.01 | -0.17 | 0.21 | 0.03 | -0.09 | 0.16 | 0.01 | 0.01 | 0.11 | 0.09 | 0.10 | 0.17 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.50 | -0.31% | 0.72% | 5.7% |
| 2 | -0.21 | 0.37 | -0.28% | 0.53% | 4.2% |
| 5 | -0.23 | 0.30 | -0.31% | 0.47% | 3.7% |
| 10 | -0.24 | 0.25 | -0.32% | 0.42% | 3.4% |
| 20 | -0.25 | 0.21 | -0.35% | 0.38% | 3.0% |
| 40 | -0.20 | 0.21 | -0.29% | 0.34% | 2.7% |
| 60 | -0.18 | 0.22 | -0.25% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.30 | 0.30 | 0.30 | 0.27 | 0.28 | 0.28 | 0.27 | 0.28 | 0.28 | 0.26 | 0.27 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.82 | 1.08 | 1.82 | 1.08 | 0.73 | 0.32 |
| 2013 | 0.23 | 0.21 | -0.77 | 0.21 | -0.77 | 0.26 | -0.22 |
| 2014 | 0.45 | 1.09 | 0.23 | 1.09 | 0.23 | 0.51 | 0.05 |
| 2015 | 0.52 | 0.76 | -0.02 | 0.76 | -0.02 | 0.46 | 0.01 |
| 2016 | 0.31 | -0.77 | -1.52 | -0.77 | -1.52 | -0.64 | -1.06 |
| 2017 | 1.06 | 2.95 | 2.21 | 2.95 | 2.21 | 2.29 | 1.92 |
| 2018 | 0.28 | 0.07 | -0.65 | 0.07 | -0.65 | -0.26 | -0.67 |
| 2019 | -0.24 | 0.01 | -0.85 | 0.01 | -0.85 | -1.52 | -1.99 |
| 2020 | -0.20 | -2.46 | -3.19 | -2.46 | -3.19 | -2.60 | -3.01 |
| 2021 | 0.44 | 1.54 | 1.02 | 1.54 | 1.02 | 2.25 | 1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -84% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.69% against 0.66%).
- Against the market: long side 0.65% a year (Sharpe 0.61), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.53%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.26% | 0.33 | 0.32 |
| mid | 30% | 0.20% | 0.26 | 0.33 |
| high | 30% | 0.20% | 0.28 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.064% | 9.8% | 985 |
| GME@2004-01-02 | GME | -0.037% | -5.6% | 2285 |
| NFLX@2004-01-02 | NFLX | -0.035% | -5.3% | 2517 |
| SM@2004-01-02 | SM | -0.032% | -4.8% | 2307 |
| TROX@2012-06-18 | TROX | 0.030% | 4.6% | 1658 |
| REGN@2004-01-02 | REGN | -0.030% | -4.5% | 2517 |
| CLF@2004-01-02 | CLF | -0.030% | -4.5% | 2223 |
| FIZ@2004-01-02 | FIZZ | 0.029% | 4.4% | 1471 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 4.2% | 2331 |
| MARA@2014-07-28 | MARA | -0.027% | -4.1% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00148 | 172.2% | 0.2551% | 3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1880% | 2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00113 | 120.1% | 0.1358% | 2.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00164 | 74.6% | 0.1227% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1224% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00084 | 134.8% | -0.1126% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00121 | -92.8% | 0.1119% | 1.7% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00106 | 103.9% | -0.1106% | -1.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00118 | 92.8% | -0.1090% | -1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00126 | 84.2% | -0.1063% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.32 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **60,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
