# r2_pa25_cluster_rel_rev__1530_c3

(b) with the partial day t and clusters cut to n / 3.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.37 / 1.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.92 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.90% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.31 | 1.05 |
| residual Sharpe after momentum and reversal | 1.19 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.10 |
| rank IC x 100 | 0.34 | 0.34 |
| IC t-stat | 3.27 | 2.95 |
| P&L t-stat, gross, unsmoothed | 3.25 | 2.82 |
| Sharpe, gross, best-net half-life | 0.87 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.31 | **1.19** | 0.01 | 0.55 | 0.71 |
| unsmoothed (h0) | 1.31 | 1.19 | 0.01 | 0.55 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.38 | 0.01 | -0.11 | 0.07 | 0.26 | -0.41 | -0.56 | -0.11 | -0.32 | 0.19 | 0.30 | 0.19 | 0.21 | -0.07 | 0.62 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 1.31 | -4.65% | 7.56% | 60.0% |
| 2 | -0.60 | 1.23 | -1.47% | 4.26% | 33.8% |
| 5 | -0.17 | 1.20 | -0.41% | 3.07% | 24.4% |
| 10 | 0.02 | 1.09 | 0.05% | 2.34% | 18.6% |
| 20 | 0.09 | 0.87 | 0.23% | 1.70% | 13.5% |
| 40 | 0.01 | 0.58 | 0.03% | 1.26% | 10.0% |
| 60 | -0.06 | 0.42 | -0.15% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.03 | 0.02 | 0.03 | 0.01 | -0.02 | -0.06 | -0.01 | 0.01 | 0.00 | 0.03 | 0.04 | 0.03 | 0.02 | 0.00 | 0.00 | 0.04 | -0.09 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 2.76 | -3.72 | 2.76 | -3.72 | 2.80 | 1.72 |
| 2013 | 0.60 | 2.99 | -4.82 | 2.99 | -4.82 | 0.15 | -1.16 |
| 2014 | 0.28 | 0.47 | -4.40 | 0.47 | -4.40 | -0.88 | -1.76 |
| 2015 | 0.43 | 1.63 | -3.57 | 1.63 | -3.57 | -0.72 | -1.58 |
| 2016 | 0.14 | 1.11 | -3.68 | 1.11 | -3.68 | 2.23 | 1.14 |
| 2017 | 0.43 | 1.93 | -4.97 | 1.93 | -4.97 | 0.85 | -0.39 |
| 2018 | 0.35 | 2.31 | -3.69 | 2.31 | -3.69 | 0.22 | -0.96 |
| 2019 | -0.16 | -0.75 | -5.62 | -0.75 | -5.62 | 1.29 | 0.28 |
| 2020 | 0.73 | 2.30 | 0.94 | 2.30 | 0.94 | 1.67 | 1.28 |
| 2021 | 0.12 | 0.95 | -1.87 | 0.95 | -1.87 | 1.18 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.31

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 3.14% against 3.17%).
- Against the market: long side 1.61% a year (Sharpe 1.21), short side 1.56% (Sharpe 1.29; positive = its names lagged the market); long share 51%. Raw: long 9.49%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.40% | 1.37 | 0.32 |
| mid | 34% | 1.08% | 1.01 | 0.34 |
| high | 22% | 0.69% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.057% | -1.8% | 1938 |
| MGNX@2013-10-10 | MGNX | 0.040% | 1.3% | 1459 |
| GDOT@2010-07-22 | GDOT | 0.029% | 0.9% | 2412 |
| GCO@2004-01-02 | GCO | 0.029% | 0.9% | 2475 |
| GME@2004-01-02 | GME | -0.028% | -0.9% | 2085 |
| AVAN@2008-04-07 | CLDX | -0.024% | -0.7% | 895 |
| BMI@2004-01-02 | BMI | 0.023% | 0.7% | 2327 |
| ITRI@2004-01-02 | ITRI | 0.023% | 0.7% | 2515 |
| BTE@2006-03-27 | BTE | -0.023% | -0.7% | 853 |
| FN@2010-06-25 | FN | 0.022% | 0.7% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 230.9% | 0.2637% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2357% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1375% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00141 | 95.2% | -0.1345% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00112 | 109.7% | 0.1228% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00121 | 99.8% | 0.1207% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1192% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00091 | 124.5% | 0.1131% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00071 | 145.0% | 0.1033% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00114 | 89.7% | -0.1019% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.32 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **50,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
