# r2_fc3_fund_breadth__cash_xesue

__cash minus its cross-sectional fit on the rank of EPS SUE.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 2.00 |
| IC t-stat (Newey-West, 10 lags) | 5.84 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 5.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.65 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.64 | 0.53 |
| residual Sharpe after momentum and reversal | 0.52 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.66 |
| rank IC x 100 | 0.42 | 0.44 |
| IC t-stat | 5.84 | 5.71 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.60 |
| Sharpe, gross, best-net half-life | 0.66 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.52** | 0.16 | 0.01 | 0.23 |
| unsmoothed (h0) | 0.64 | 0.52 | 0.13 | 0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.03 | 0.01 | -0.01 | -0.05 | 0.40 | -0.06 | 0.09 | 0.12 | -0.23 | -0.18 | -0.08 | -0.08 | 0.29 | 0.26 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.64 | 0.02% | 0.62% | 4.9% |
| 2 | -0.10 | 0.44 | -0.14% | 0.51% | 4.0% |
| 5 | -0.10 | 0.41 | -0.14% | 0.47% | 3.7% |
| 10 | -0.02 | 0.46 | -0.03% | 0.44% | 3.5% |
| 20 | 0.08 | 0.53 | 0.12% | 0.40% | 3.2% |
| 40 | 0.23 | 0.64 | 0.34% | 0.35% | 2.8% |
| 60 | 0.27 | 0.66 | 0.41% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.36 | 0.34 | 0.34 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.33 | 0.34 | 0.33 | 0.35 | 0.34 | 0.33 | 0.32 | 0.31 | 0.31 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 2.11 | 1.64 | 2.20 | 1.44 | 2.11 | 1.64 |
| 2013 | 0.16 | 0.39 | -0.16 | 0.40 | -0.49 | 0.39 | -0.16 |
| 2014 | 0.42 | 1.07 | 0.57 | 1.11 | 0.33 | 1.07 | 0.57 |
| 2015 | 0.48 | 0.58 | 0.12 | 0.35 | -0.37 | 0.58 | 0.12 |
| 2016 | 0.32 | -0.65 | -1.10 | -1.04 | -1.76 | -0.65 | -1.10 |
| 2017 | 0.89 | 2.52 | 2.16 | 2.73 | 2.07 | 2.52 | 2.16 |
| 2018 | 0.77 | 1.54 | 1.15 | 2.06 | 1.42 | 1.54 | 1.15 |
| 2019 | 0.02 | -0.96 | -1.32 | 0.59 | -0.05 | -0.96 | -1.32 |
| 2020 | -0.18 | -1.42 | -1.72 | -2.04 | -2.48 | -1.42 | -1.72 |
| 2021 | 0.66 | 2.67 | 2.33 | 2.16 | 1.56 | 2.67 | 2.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -11% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 0.96% against 1.00%).
- Against the market: long side 0.80% a year (Sharpe 0.57), short side 0.19% (Sharpe 0.17; positive = its names lagged the market); long share 81%. Raw: long 8.67%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.07 | 0.33 |
| mid | 84% | 0.84% | 0.91 | 0.32 |
| high | 22% | 0.22% | 0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -5.7% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.054% | 5.4% | 420 |
| ALGN@2004-01-02 | ALGN | -0.045% | -4.5% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.045% | 4.5% | 967 |
| IMMU@2004-01-02 |  | -0.043% | -4.3% | 840 |
| WTW@2004-01-02 | WW | -0.043% | -4.3% | 2411 |
| TROX@2012-06-18 | TROX | 0.042% | 4.2% | 1491 |
| ABMD@2004-01-02 | ABMD | 0.041% | 4.1% | 2410 |
| CWH@2016-10-07 | CWH | 0.040% | 4.0% | 1070 |
| STMP@2004-01-02 |  | 0.040% | 4.0% | 2424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00140 | 146.0% | 0.2048% | 2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00179 | -92.8% | 0.1661% | 1.7% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 130.4% | -0.1627% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00186 | 85.3% | -0.1590% | -1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00145 | 98.0% | -0.1418% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00108 | 130.0% | 0.1401% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00128 | 103.9% | -0.1333% | -1.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00222 | -57.4% | 0.1273% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00094 | 134.8% | -0.1266% | -1.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00150 | 84.2% | -0.1263% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -61% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.95% against 0.88%).
- Against the market: long side 0.72% a year (Sharpe 0.57), short side 0.16% (Sharpe 0.15; positive = its names lagged the market); long share 82%. Raw: long 8.58%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.18% | 0.23 | 0.32 |
| mid | 48% | 0.42% | 0.50 | 0.32 |
| high | 32% | 0.28% | 0.38 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.064% | -7.3% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.038% | 4.3% | 420 |
| EBIX@2004-01-02 | EBIX | -0.037% | -4.2% | 2402 |
| MGNX@2013-10-10 | MGNX | -0.036% | -4.1% | 1742 |
| MDCA@2004-01-02 | MDCA | 0.034% | 3.9% | 692 |
| LPSN@2004-01-02 | LPSN | -0.033% | -3.7% | 2404 |
| PPC@2009-12-29 | PPC | 0.033% | 3.7% | 2333 |
| TUP@2004-01-02 | TUP | 0.032% | 3.6% | 2368 |
| REGN@2004-01-02 | REGN | -0.032% | -3.6% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.032% | -3.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00154 | 172.2% | 0.2650% | 3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 130.4% | -0.1741% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00118 | 134.8% | -0.1592% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1543% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00143 | 103.9% | -0.1482% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00130 | -92.8% | 0.1205% | 1.4% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00128 | 92.8% | -0.1192% | -1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00124 | 95.9% | -0.1185% | -1.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00171 | -68.0% | 0.1164% | 1.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00140 | 82.2% | 0.1150% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.42 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **21,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
