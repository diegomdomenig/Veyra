# r2_pa1_etf_resid_s__w120

PA1 with a 120-session fit and OU window (plateau check).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.78 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.64 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.95% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.93 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.02 | 0.92 |
| residual Sharpe after momentum and reversal | 0.78 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.98 |
| rank IC x 100 | 0.19 | 0.22 |
| IC t-stat | 1.81 | 1.91 |
| P&L t-stat, gross, unsmoothed | 2.64 | 2.57 |
| Sharpe, gross, best-net half-life | 0.97 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.43 |
| best-net half-life | 5 | 5 |
| style R² | 0.33 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.02 | **0.78** | -0.06 | 0.35 | 0.38 |
| unsmoothed (h0) | 1.02 | 0.72 | -0.03 | 0.45 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.00 | -0.12 | 0.04 | 0.22 | -0.16 | -0.42 | 0.01 | -0.22 | 0.08 | 0.18 | 0.16 | 0.04 | -0.00 | 0.33 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 1.02 | -0.80% | 2.96% | 23.5% |
| 2 | 0.29 | 1.02 | 0.64% | 1.33% | 10.6% |
| 5 | 0.39 | 0.97 | 0.80% | 0.93% | 7.4% |
| 10 | 0.32 | 0.81 | 0.62% | 0.73% | 5.8% |
| 20 | 0.21 | 0.63 | 0.41% | 0.61% | 4.8% |
| 40 | 0.07 | 0.44 | 0.16% | 0.53% | 4.2% |
| 60 | 0.03 | 0.36 | 0.07% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.19 | 0.17 | 0.19 | 0.19 | 0.18 | 0.16 | 0.14 | 0.11 | 0.09 | 0.06 | 0.03 | 0.00 | 0.01 | 0.00 | -0.03 | -0.04 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.91 | 0.76 | 1.78 | -0.64 | 2.34 | 1.51 |
| 2013 | -0.08 | -0.69 | -2.07 | -0.91 | -3.74 | -0.54 | -1.54 |
| 2014 | 0.23 | 0.16 | -0.89 | -0.10 | -2.19 | -0.10 | -0.88 |
| 2015 | -0.11 | 0.24 | -0.74 | 0.30 | -1.70 | 0.09 | -0.62 |
| 2016 | 0.53 | 2.19 | 1.07 | 2.14 | -0.05 | 2.15 | 1.32 |
| 2017 | 0.13 | 0.68 | -0.49 | 0.72 | -1.75 | 0.57 | -0.30 |
| 2018 | 0.08 | 0.87 | -0.25 | 1.04 | -1.16 | 0.63 | -0.21 |
| 2019 | 0.23 | 0.69 | -0.27 | 0.44 | -1.51 | 0.89 | 0.17 |
| 2020 | 0.51 | 2.02 | 1.68 | 2.27 | 1.67 | 1.87 | 1.59 |
| 2021 | 0.10 | 1.40 | 0.65 | 1.25 | -0.12 | 1.22 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.02

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.28% against 2.22%).
- Against the market: long side 1.09% a year (Sharpe 1.05), short side 1.13% (Sharpe 0.90; positive = its names lagged the market); long share 49%. Raw: long 8.94%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.72% | 0.79 | 0.33 |
| mid | 32% | 0.72% | 0.82 | 0.33 |
| high | 35% | 0.78% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IDIX@2004-07-22 | IDIX | -0.031% | -1.4% | 247 |
| TGI@2004-01-02 | TGI | 0.031% | 1.4% | 2393 |
| INSM@2004-01-02 | INSM | 0.030% | 1.3% | 1932 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.3% | 1770 |
| X@2004-01-02 | X | -0.028% | -1.3% | 2337 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.2% | 1330 |
| HIBB@2004-01-02 | HIBB | -0.025% | -1.1% | 2341 |
| RH@2012-11-02 | RH | -0.025% | -1.1% | 1888 |
| AMHC@2004-01-02 | TVTY | -0.024% | -1.1% | 2212 |
| PETD@2004-01-02 | PDCE | 0.024% | 1.1% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00120 | 229.0% | -0.2759% | -1.2% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00076 | 281.1% | -0.2138% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2044% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00100 | 170.8% | 0.1700% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1457% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00115 | 120.1% | -0.1379% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1260% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1159% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1139% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00044 | 230.9% | 0.1005% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.46% against 2.41%).
- Against the market: long side 1.10% a year (Sharpe 1.01), short side 1.31% (Sharpe 0.93; positive = its names lagged the market); long share 46%. Raw: long 8.96%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.91% | 0.96 | 0.33 |
| mid | 36% | 0.86% | 0.90 | 0.33 |
| high | 26% | 0.64% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.036% | -1.5% | 1698 |
| INSM@2004-01-02 | INSM | 0.029% | 1.2% | 1873 |
| IDIX@2004-07-22 | IDIX | -0.029% | -1.2% | 228 |
| X@2004-01-02 | X | -0.029% | -1.2% | 2277 |
| ITCI@2014-01-31 | ITCI | -0.029% | -1.2% | 1343 |
| MGNX@2013-10-10 | MGNX | 0.026% | 1.1% | 1281 |
| GCO@2004-01-02 | GCO | 0.026% | 1.1% | 2458 |
| TGI@2004-01-02 | TGI | 0.025% | 1.1% | 2338 |
| CLVS@2011-11-16 | CLVS | -0.025% | -1.0% | 1476 |
| AHC@2004-01-02 | HES | 0.025% | 1.0% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00116 | 229.0% | -0.2663% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00118 | 193.5% | -0.2276% | -0.9% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00079 | 281.1% | -0.2218% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1685% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00121 | 119.6% | 0.1447% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00115 | 121.7% | 0.1396% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1369% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1271% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1173% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00105 | 109.7% | 0.1156% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.08 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **1,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
