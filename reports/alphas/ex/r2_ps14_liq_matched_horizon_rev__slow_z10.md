# r2_ps14_liq_matched_horizon_rev__slow_z10

-Z_10 to t-1 only in the slowest third (slow > 2/3): the sharp test.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.63 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.77 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 17% / -6% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.24% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.67 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.73 | 0.58 |
| residual Sharpe after momentum and reversal | 0.63 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.67 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.22 | 0.21 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.66 |
| Sharpe, gross, best-net half-life | 0.70 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.22 |
| best-net half-life | 20 | 40 |
| style R² | 0.49 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.77 | **0.63** | -0.17 | 0.30 | 0.38 |
| unsmoothed (h0) | 0.73 | 0.23 | -0.02 | 0.49 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.27 | -0.10 | -0.15 | 0.10 | 0.17 | -0.46 | -0.37 | -0.18 | -0.25 | 0.24 | 0.31 | 0.25 | 0.25 | -0.13 | 0.49 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | 0.73 | -4.29% | 5.79% | 46.0% |
| 2 | -0.71 | 0.68 | -1.59% | 2.86% | 22.7% |
| 5 | -0.33 | 0.72 | -0.72% | 2.04% | 16.2% |
| 10 | -0.05 | 0.77 | -0.12% | 1.53% | 12.2% |
| 20 | 0.08 | 0.70 | 0.17% | 1.12% | 8.9% |
| 40 | 0.07 | 0.53 | 0.15% | 0.81% | 6.4% |
| 60 | 0.02 | 0.41 | 0.04% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | -0.02 | 0.02 | 0.01 | 0.02 | 0.03 | 0.02 | 0.08 | 0.06 | 0.05 | -0.04 | -0.07 | -0.02 | -0.01 | 0.02 | 0.00 | 0.01 | -0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.42 | 0.18 | 0.24 | -4.61 | 2.12 | 1.20 |
| 2013 | 0.10 | 1.77 | 0.26 | 2.44 | -3.23 | 1.79 | 0.67 |
| 2014 | -0.02 | 1.14 | -0.14 | 0.76 | -3.27 | 0.95 | -0.05 |
| 2015 | -0.03 | -1.19 | -2.30 | 0.68 | -3.83 | -1.31 | -2.06 |
| 2016 | 0.19 | 1.87 | 0.63 | 0.39 | -3.37 | 2.20 | 1.23 |
| 2017 | 0.09 | 0.96 | -0.34 | 1.04 | -3.66 | 0.62 | -0.30 |
| 2018 | 0.01 | 0.14 | -0.95 | 1.03 | -2.72 | -0.07 | -0.85 |
| 2019 | -0.10 | 1.97 | 0.86 | 0.65 | -3.16 | 1.83 | 1.04 |
| 2020 | -0.03 | 0.44 | 0.08 | 1.35 | 0.30 | 0.21 | -0.08 |
| 2021 | -0.29 | 1.41 | 0.61 | -0.09 | -2.60 | 1.29 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.77

- Top 1% of name-days: 98% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.68% against 1.67%).
- Against the market: long side 1.29% a year (Sharpe 0.47), short side 0.38% (Sharpe 0.11; positive = its names lagged the market); long share 77%. Raw: long 9.16%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.64% | 0.56 | 0.41 |
| mid | 19% | 0.32% | 0.35 | 0.28 |
| high | 42% | 0.71% | 0.73 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSXw@2012-04-12 | PSX | -0.051% | -3.1% | 2136 |
| TBK@2014-11-07 | TBK | -0.038% | -2.3% | 745 |
| NTRS@2004-01-02 | NTRS | 0.038% | 2.3% | 2517 |
| CVI@2007-10-23 | CVI | -0.037% | -2.2% | 2358 |
| PPC@2009-12-29 | PPC | -0.037% | -2.2% | 1998 |
| EGOV@2004-01-02 |  | -0.035% | -2.1% | 1069 |
| ANSS@2004-01-02 | ANSS | 0.033% | 2.0% | 2517 |
| TYL@2004-01-02 | TYL | -0.033% | -2.0% | 2517 |
| SFNC@2004-01-02 | SFNC | 0.032% | 1.9% | 1949 |
| AMSF@2005-11-18 | AMSF | 0.032% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00244 | 92.6% | -0.2260% | -1.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00271 | 65.8% | -0.1785% | -1.1% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00290 | 51.2% | -0.1484% | -0.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00197 | 71.5% | 0.1408% | 0.8% |  |
| 2014-06-03 | ENSG@2007-11-09 | ENSG | -0.00359 | -37.9% | 0.1360% | 0.8% |  |
| 2019-11-27 | AVX@2004-01-02 | AVX | 0.00345 | 36.4% | 0.1253% | 0.8% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00347 | 36.0% | -0.1246% | -0.7% |  |
| 2020-03-13 | AAON@2004-01-02 | AAON | -0.00473 | 26.2% | -0.1242% | -0.7% |  |
| 2020-03-25 | AFL@2004-01-02 | AFL | 0.00447 | 26.2% | 0.1171% | 0.7% |  |
| 2020-10-29 | CASH@2005-01-12 | CASH | -0.00455 | 25.4% | -0.1157% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.77% against 1.76%).
- Against the market: long side 1.08% a year (Sharpe 0.38), short side 0.68% (Sharpe 0.18; positive = its names lagged the market); long share 62%. Raw: long 8.97%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.61% | 0.50 | 0.41 |
| mid | 20% | 0.35% | 0.34 | 0.28 |
| high | 46% | 0.80% | 0.77 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | 0.054% | 3.1% | 1833 |
| CVI@2007-10-23 | CVI | -0.054% | -3.1% | 835 |
| MSA@2004-01-02 | MSA | 0.042% | 2.4% | 2142 |
| MRTN@2004-01-02 | MRTN | 0.041% | 2.4% | 2140 |
| UNH@2004-01-02 | UNH | 0.040% | 2.3% | 2204 |
| JOE@2004-01-02 | JOE | -0.039% | -2.2% | 1699 |
| PFS@2004-01-02 | PFS | -0.039% | -2.2% | 2509 |
| BPFH@2004-01-02 |  | 0.039% | 2.2% | 1822 |
| LBTYK@2005-09-07 | LBTYK | 0.038% | 2.2% | 994 |
| WAL@2005-06-30 | WAL | -0.038% | -2.2% | 2076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00376 | 71.5% | 0.2685% | 1.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00311 | 62.9% | -0.1959% | -1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00171 | 92.6% | -0.1586% | -0.9% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00364 | -38.6% | 0.1408% | 0.8% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00390 | 36.0% | -0.1404% | -0.8% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00382 | 33.8% | -0.1290% | -0.7% |  |
| 2020-03-18 | SFL@2004-06-17 | SFL | -0.00393 | -31.0% | 0.1218% | 0.7% |  |
| 2020-03-16 | MPWR@2004-11-19 | MPWR | -0.00594 | -20.3% | 0.1206% | 0.7% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.00364 | -32.9% | 0.1197% | 0.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | -0.00228 | 48.1% | -0.1098% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **5,644**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
