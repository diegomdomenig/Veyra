# r2_ps18_lowvol_move_rev__k1

PS18 main with k = 1 (t-1 only).

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 13% / 2% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.08 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 21.3% |
| cost-model cost a year | 7.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.69% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.56 | 0.22 |
| residual Sharpe after momentum and reversal | 0.39 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.67 |
| rank IC x 100 | -0.01 | -0.01 |
| IC t-stat | -0.11 | -0.03 |
| P&L t-stat, gross, unsmoothed | 1.62 | 0.75 |
| Sharpe, gross, best-net half-life | 0.39 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.69 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.39** | -0.02 | 0.86 | 0.82 |
| unsmoothed (h0) | 0.56 | 0.08 | 0.02 | 0.46 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.34 | 0.03 | -0.12 | 0.06 | 0.23 | -0.57 | -0.47 | -0.24 | -0.31 | 0.27 | 0.35 | 0.23 | 0.25 | -0.14 | 0.69 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.68 | 0.56 | -15.59% | 16.89% | 134.0% |
| 2 | -2.08 | 0.87 | -7.40% | 10.24% | 81.3% |
| 5 | -1.06 | 0.86 | -4.03% | 7.03% | 55.8% |
| 10 | -0.59 | 0.82 | -2.26% | 5.12% | 40.6% |
| 20 | -0.39 | 0.63 | -1.50% | 3.69% | 29.3% |
| 40 | -0.34 | 0.39 | -1.36% | 2.68% | 21.3% |
| 60 | -0.35 | 0.26 | -1.44% | 2.25% | 17.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.03 | 0.11 | -0.21 | -0.16 | -0.01 | -0.05 | -0.03 | -0.25 | -0.10 | 0.07 | 0.07 | 0.11 | -0.15 | -0.14 | 0.03 | 0.04 | -0.01 | -0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.50 | -3.65 | 2.44 | -8.71 | 1.61 | 0.54 |
| 2013 | 0.11 | 2.36 | -5.01 | 1.70 | -12.09 | 0.52 | -0.83 |
| 2014 | -0.46 | -0.45 | -4.99 | -1.65 | -11.89 | -0.36 | -1.32 |
| 2015 | 0.21 | 0.80 | -3.23 | 0.50 | -7.43 | -1.29 | -1.97 |
| 2016 | -0.19 | -0.08 | -4.35 | 0.61 | -7.05 | 1.61 | 0.51 |
| 2017 | 0.04 | 1.26 | -4.28 | 1.06 | -9.31 | 0.44 | -0.70 |
| 2018 | 0.30 | 1.18 | -3.76 | 1.68 | -7.66 | -0.17 | -1.12 |
| 2019 | -0.64 | -0.87 | -5.38 | -1.50 | -10.84 | 1.44 | 0.47 |
| 2020 | 0.34 | 2.18 | 0.91 | 1.30 | -1.53 | 0.54 | 0.19 |
| 2021 | -0.33 | 0.28 | -2.08 | -0.01 | -4.87 | 0.63 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 82% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.06% against 3.09%).
- Against the market: long side 1.67% a year (Sharpe 0.80), short side 1.42% (Sharpe 0.88; positive = its names lagged the market); long share 54%. Raw: long 9.55%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.55% | 0.40 | 0.34 |
| mid | 43% | 1.32% | 0.89 | 0.34 |
| high | 39% | 1.22% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -1.3% | 2285 |
| LCI@2004-01-02 | LCI | 0.034% | 1.1% | 1639 |
| CLVS@2011-11-16 | CLVS | 0.033% | 1.1% | 1913 |
| CVI@2007-10-23 | CVI | -0.032% | -1.0% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.031% | 1.0% | 1087 |
| BZH@2004-01-02 | BZH | 0.030% | 1.0% | 2307 |
| AVII@2004-01-02 | SRPT | -0.028% | -0.9% | 2328 |
| ARVN@2018-09-27 | ARVN | -0.026% | -0.8% | 525 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.8% | 2390 |
| NBL@2004-01-02 |  | 0.026% | 0.8% | 2210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00141 | 171.6% | 0.2422% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00108 | 199.7% | -0.2153% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00127 | 146.0% | 0.1853% | 0.6% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00401 | -41.2% | 0.1651% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00147 | 95.1% | -0.1397% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00119 | 109.7% | 0.1305% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00044 | 281.1% | -0.1250% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00100 | 124.5% | 0.1247% | 0.4% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00384 | -29.0% | 0.1113% | 0.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00128 | 86.9% | 0.1112% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.50% against 1.55%).
- Against the market: long side 0.90% a year (Sharpe 0.55), short side 0.65% (Sharpe 0.51; positive = its names lagged the market); long share 58%. Raw: long 8.78%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.48% | 0.41 | 0.34 |
| mid | 38% | 0.59% | 0.46 | 0.33 |
| high | 31% | 0.48% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -4.0% | 2285 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 2.1% | 1087 |
| LCI@2004-01-02 | LCI | 0.028% | 1.8% | 1639 |
| FOLD@2007-05-31 | FOLD | 0.025% | 1.6% | 1783 |
| TSRO@2012-06-28 |  | 0.025% | 1.6% | 1401 |
| EROS@2013-11-13 | EROS | -0.024% | -1.5% | 963 |
| WATT@2014-03-28 | WATT | 0.024% | 1.5% | 669 |
| FLXN@2014-02-12 |  | 0.024% | 1.5% | 1232 |
| HOLI@2008-08-01 | HOLI | 0.023% | 1.5% | 2390 |
| GGC@2004-01-02 |  | -0.023% | -1.5% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00120 | 168.1% | 0.2010% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1656% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00141 | 103.9% | -0.1463% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1333% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1289% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1253% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1249% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00105 | 110.5% | 0.1158% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1129% | 0.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00124 | 82.0% | 0.1020% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **16,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
