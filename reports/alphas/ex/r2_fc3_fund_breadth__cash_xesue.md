# r2_fc3_fund_breadth__cash_xesue

__cash minus its cross-sectional fit on the rank of EPS SUE.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.03 |
| IC t-stat (Newey-West, 10 lags) | 5.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 5.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.65 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.66 | 0.54 |
| residual Sharpe after momentum and reversal | 0.52 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.66 |
| rank IC x 100 | 0.42 | 0.44 |
| IC t-stat | 5.92 | 5.79 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.63 |
| Sharpe, gross, best-net half-life | 0.66 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.52** | 0.16 | 0.01 | 0.23 |
| unsmoothed (h0) | 0.66 | 0.53 | 0.13 | 0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.03 | 0.01 | -0.01 | -0.05 | 0.41 | -0.06 | 0.09 | 0.12 | -0.23 | -0.18 | -0.08 | -0.09 | 0.29 | 0.26 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.66 | 0.04% | 0.62% | 4.9% |
| 2 | -0.09 | 0.45 | -0.12% | 0.51% | 4.0% |
| 5 | -0.09 | 0.42 | -0.13% | 0.47% | 3.7% |
| 10 | -0.01 | 0.47 | -0.02% | 0.44% | 3.5% |
| 20 | 0.09 | 0.54 | 0.13% | 0.40% | 3.2% |
| 40 | 0.24 | 0.65 | 0.35% | 0.35% | 2.8% |
| 60 | 0.27 | 0.66 | 0.41% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.37 | 0.35 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.35 | 0.35 | 0.33 | 0.32 | 0.32 | 0.31 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 2.05 | 1.59 | 2.21 | 1.45 | 2.05 | 1.59 |
| 2013 | 0.18 | 0.47 | -0.08 | 0.41 | -0.49 | 0.47 | -0.08 |
| 2014 | 0.42 | 1.02 | 0.52 | 1.05 | 0.27 | 1.02 | 0.52 |
| 2015 | 0.49 | 0.60 | 0.13 | 0.34 | -0.38 | 0.60 | 0.13 |
| 2016 | 0.31 | -0.70 | -1.15 | -1.01 | -1.73 | -0.70 | -1.15 |
| 2017 | 0.89 | 2.53 | 2.16 | 2.72 | 2.07 | 2.53 | 2.16 |
| 2018 | 0.77 | 1.56 | 1.17 | 2.07 | 1.42 | 1.56 | 1.17 |
| 2019 | 0.03 | -0.99 | -1.35 | 0.58 | -0.05 | -0.99 | -1.35 |
| 2020 | -0.17 | -1.43 | -1.73 | -2.01 | -2.44 | -1.43 | -1.73 |
| 2021 | 0.67 | 2.75 | 2.40 | 2.30 | 1.71 | 2.75 | 2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -14% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 0.96% against 1.00%).
- Against the market: long side 0.79% a year (Sharpe 0.56), short side 0.20% (Sharpe 0.17; positive = its names lagged the market); long share 80%. Raw: long 8.66%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.05% | -0.06 | 0.33 |
| mid | 85% | 0.84% | 0.91 | 0.32 |
| high | 20% | 0.20% | 0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -5.8% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.054% | 5.4% | 420 |
| SNAP@2017-03-02 | SNAP | 0.045% | 4.5% | 967 |
| ALGN@2004-01-02 | ALGN | -0.045% | -4.5% | 2517 |
| IMMU@2004-01-02 |  | -0.043% | -4.4% | 840 |
| WTW@2004-01-02 | WW | -0.043% | -4.3% | 2411 |
| TROX@2012-06-18 | TROX | 0.042% | 4.2% | 1491 |
| ABMD@2004-01-02 | ABMD | 0.041% | 4.1% | 2410 |
| CWH@2016-10-07 | CWH | 0.040% | 4.0% | 1070 |
| STMP@2004-01-02 |  | 0.039% | 4.0% | 2424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00140 | 146.0% | 0.2045% | 2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00179 | -92.8% | 0.1659% | 1.7% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00124 | 130.4% | -0.1623% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00186 | 85.3% | -0.1589% | -1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00146 | 98.0% | -0.1427% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00108 | 130.0% | 0.1401% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00130 | 103.9% | -0.1347% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00095 | 134.8% | -0.1277% | -1.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00222 | -57.4% | 0.1274% | 1.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00150 | 84.2% | -0.1264% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: -60% of the gross P&L (11% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.97% against 0.91%).
- Against the market: long side 0.72% a year (Sharpe 0.57), short side 0.18% (Sharpe 0.17; positive = its names lagged the market); long share 80%. Raw: long 8.59%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.19% | 0.24 | 0.32 |
| mid | 48% | 0.43% | 0.51 | 0.32 |
| high | 31% | 0.28% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -7.0% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.038% | 4.2% | 420 |
| EBIX@2004-01-02 | EBIX | -0.037% | -4.1% | 2402 |
| MGNX@2013-10-10 | MGNX | -0.036% | -4.0% | 1742 |
| MDCA@2004-01-02 | MDCA | 0.034% | 3.8% | 692 |
| LPSN@2004-01-02 | LPSN | -0.033% | -3.7% | 2404 |
| TUP@2004-01-02 | TUP | 0.032% | 3.5% | 2368 |
| REGN@2004-01-02 | REGN | -0.032% | -3.5% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.032% | -3.5% | 2075 |
| MTW@2004-01-02 | MTW | -0.032% | -3.5% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00154 | 172.2% | 0.2652% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 130.4% | -0.1735% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00119 | 134.8% | -0.1599% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00068 | 230.9% | -0.1559% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00142 | 103.9% | -0.1474% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00129 | -92.8% | 0.1199% | 1.3% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00129 | 92.8% | -0.1193% | -1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00124 | 95.9% | -0.1192% | -1.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00171 | -68.0% | 0.1164% | 1.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00139 | 82.2% | 0.1139% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.43 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **58,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
