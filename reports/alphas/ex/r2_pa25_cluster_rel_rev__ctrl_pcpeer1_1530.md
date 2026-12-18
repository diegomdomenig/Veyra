# r2_pa25_cluster_rel_rev__ctrl_pcpeer1_1530

Control (rx_stat_pcpeer_rev1 at decision-1 timing): minus the partial day t's gap to the top 10 residual-correlation peers.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.08** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.16 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.81 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -2.50 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 29.2% |
| cost-model cost a year | 11.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 1.09% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.77 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.85 | 0.54 |
| residual Sharpe after momentum and reversal | 0.74 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 0.81 |
| rank IC x 100 | 0.54 | 0.51 |
| IC t-stat | 3.76 | 3.24 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.61 |
| Sharpe, gross, best-net half-life | 0.71 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.26 |
| best-net half-life | 20 | 40 |
| style R² | 0.70 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.08 | **0.74** | 0.01 | 0.73 | 0.57 |
| unsmoothed (h0) | 0.85 | 0.59 | 0.03 | 0.27 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.08 | -0.12 | 0.07 | 0.25 | -0.32 | -0.70 | -0.08 | -0.33 | 0.16 | 0.27 | 0.14 | 0.18 | -0.03 | 0.70 | -1.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.25 | 0.85 | -14.58% | 16.68% | 132.4% |
| 2 | -1.81 | 1.08 | -6.50% | 10.12% | 80.3% |
| 5 | -0.85 | 1.07 | -3.18% | 6.93% | 55.0% |
| 10 | -0.46 | 0.97 | -1.72% | 5.06% | 40.2% |
| 20 | -0.36 | 0.71 | -1.33% | 3.68% | 29.2% |
| 40 | -0.39 | 0.40 | -1.47% | 2.72% | 21.6% |
| 60 | -0.45 | 0.22 | -1.73% | 2.33% | 18.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | -0.05 | -0.10 | 0.05 | -0.15 | -0.19 | 0.00 | -0.00 | -0.07 | -0.23 | -0.11 | 0.05 | 0.09 | 0.05 | -0.12 | -0.09 | 0.01 | 0.00 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 2.27 | -4.23 | -0.07 | -11.65 | 2.48 | 0.66 |
| 2013 | 0.63 | 2.17 | -4.51 | 1.25 | -10.62 | 1.11 | -1.00 |
| 2014 | 0.70 | 0.21 | -3.96 | 0.79 | -7.77 | -0.92 | -2.11 |
| 2015 | 0.91 | 1.21 | -3.27 | 1.37 | -7.15 | -0.36 | -1.64 |
| 2016 | 1.15 | 1.75 | -2.38 | 2.72 | -4.72 | 2.02 | 0.49 |
| 2017 | 0.72 | 1.43 | -4.45 | 1.41 | -9.13 | 0.92 | -0.93 |
| 2018 | 0.22 | 2.60 | -2.60 | 1.69 | -8.16 | 0.50 | -1.19 |
| 2019 | 0.29 | -0.76 | -5.03 | -0.16 | -8.85 | 0.50 | -1.10 |
| 2020 | 0.47 | 1.73 | 0.49 | 0.62 | -2.12 | 1.27 | 0.77 |
| 2021 | 0.46 | 0.71 | -1.59 | 0.76 | -4.14 | 0.60 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.08

- Top 1% of name-days: 44% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 3.94% against 3.86%).
- Against the market: long side 1.92% a year (Sharpe 0.89), short side 1.94% (Sharpe 1.11; positive = its names lagged the market); long share 50%. Raw: long 9.80%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.69% | 1.11 | 0.34 |
| mid | 34% | 1.31% | 0.86 | 0.34 |
| high | 22% | 0.87% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.050% | -1.3% | 2517 |
| CWEI@2004-01-02 |  | -0.042% | -1.1% | 1340 |
| ASPS@2009-08-10 | ASPS | -0.039% | -1.0% | 2169 |
| LCI@2004-01-02 | LCI | 0.035% | 0.9% | 1588 |
| SNTA@2007-02-06 | MDGL | 0.035% | 0.9% | 1293 |
| ICPT@2012-10-11 | ICPT | -0.035% | -0.9% | 2011 |
| Z@2011-07-20 | Z | -0.033% | -0.9% | 2322 |
| SUPN@2012-05-01 | SUPN | 0.033% | 0.8% | 1635 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 0.8% | 1083 |
| RAD@2004-01-02 | RAD | -0.032% | -0.8% | 1442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00140 | 281.1% | -0.3935% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00151 | 145.0% | 0.2182% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00143 | 146.0% | 0.2092% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 130.4% | 0.1906% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1773% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00075 | 230.9% | -0.1725% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00171 | 99.8% | 0.1702% | 0.4% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00263 | -55.6% | -0.1460% | -0.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00150 | 96.0% | -0.1437% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1402% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.46% against 2.36%).
- Against the market: long side 0.93% a year (Sharpe 0.53), short side 1.43% (Sharpe 0.98; positive = its names lagged the market); long share 39%. Raw: long 8.81%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.85% | 1.45 | 0.34 |
| mid | 22% | 0.51% | 0.40 | 0.34 |
| high | -0% | -0.00% | -0.00 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.046% | -2.0% | 2165 |
| BAS@2005-12-09 | BAS | -0.044% | -1.9% | 1381 |
| MBI@2004-01-02 | MBI | -0.043% | -1.8% | 2517 |
| GES@2004-01-02 | GES | 0.041% | 1.7% | 2517 |
| Z@2011-07-20 | Z | -0.040% | -1.7% | 2318 |
| AMC@2013-12-18 | AMC | -0.039% | -1.6% | 1484 |
| HNI@2004-01-02 | HNI | 0.034% | 1.4% | 2517 |
| NLNK@2011-11-11 | NLNK | -0.032% | -1.4% | 1046 |
| IGT@2004-01-02 | IGT | 0.032% | 1.3% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.031% | 1.3% | 1908 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2338% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1987% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1839% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1796% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00116 | 151.2% | -0.1760% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00157 | 108.0% | 0.1700% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1584% | 0.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00156 | 92.4% | -0.1440% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00097 | 146.0% | 0.1410% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1400% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.33 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **47,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
