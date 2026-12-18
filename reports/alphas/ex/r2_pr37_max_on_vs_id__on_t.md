# r2_pr37_max_on_vs_id__on_t

Minus overnight MAX including the gap into session t (known at the open).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.85 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.83% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.33 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.33 |
| residual Sharpe after momentum and reversal | 1.01 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.32 |
| rank IC x 100 | 0.17 | -0.01 |
| IC t-stat | 2.18 | -0.14 |
| P&L t-stat, gross, unsmoothed | 2.85 | 1.12 |
| Sharpe, gross, best-net half-life | 0.89 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | -0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.21 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.93 | **1.01** | -0.06 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.92 | 0.92 | -0.04 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.16 | -0.09 | 0.11 | -0.04 | 0.13 | -0.22 | 0.08 | 0.07 | -0.17 | -0.04 | -0.06 | -0.02 | -0.06 | 0.05 | 0.21 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.92 | -1.00% | 2.28% | 18.1% |
| 2 | -0.04 | 0.91 | -0.07% | 1.33% | 10.5% |
| 5 | 0.16 | 0.93 | 0.27% | 1.06% | 8.4% |
| 10 | 0.26 | 0.89 | 0.46% | 0.88% | 7.0% |
| 20 | 0.24 | 0.75 | 0.45% | 0.72% | 5.7% |
| 40 | 0.16 | 0.57 | 0.31% | 0.58% | 4.6% |
| 60 | 0.09 | 0.46 | 0.18% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.13 | 0.12 | 0.09 | 0.09 | 0.10 | 0.11 | 0.10 | 0.15 | 0.13 | 0.08 | 0.07 | 0.05 | 0.05 | 0.06 | 0.04 | 0.03 | 0.03 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.57 | -0.47 | 0.63 | -1.48 | 0.65 | -0.21 |
| 2013 | 0.14 | 0.94 | -0.20 | 0.53 | -1.77 | 0.76 | -0.18 |
| 2014 | 0.45 | 2.53 | 1.42 | 2.45 | 0.17 | 2.40 | 1.52 |
| 2015 | -0.01 | 0.82 | -0.22 | 1.00 | -1.08 | 0.61 | -0.26 |
| 2016 | 0.03 | 0.35 | -0.49 | 1.30 | -0.52 | 0.26 | -0.42 |
| 2017 | 0.07 | 0.20 | -0.82 | 0.34 | -1.67 | 0.35 | -0.49 |
| 2018 | 0.32 | 2.68 | 1.68 | 2.70 | 0.70 | 2.60 | 1.79 |
| 2019 | -0.20 | 0.45 | -0.53 | -1.10 | -2.99 | 1.19 | 0.36 |
| 2020 | 1.07 | 2.04 | 1.59 | 2.50 | 1.64 | 1.65 | 1.27 |
| 2021 | -0.37 | -0.56 | -1.12 | -0.99 | -2.15 | -0.45 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.93

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.50% against 1.58%).
- Against the market: long side 0.78% a year (Sharpe 0.73), short side 0.85% (Sharpe 0.82; positive = its names lagged the market); long share 48%. Raw: long 8.61%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.24% | 0.25 | 0.34 |
| mid | 50% | 0.78% | 0.86 | 0.34 |
| high | 35% | 0.55% | 0.63 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -3.7% | 2285 |
| STMP@2004-01-02 |  | 0.048% | 3.1% | 2475 |
| TDSC@2004-01-02 | DDD | -0.042% | -2.7% | 2434 |
| MGNX@2013-10-10 | MGNX | 0.036% | 2.3% | 1742 |
| AERI@2013-10-25 | AERI | 0.035% | 2.2% | 1723 |
| AVII@2004-01-02 | SRPT | 0.033% | 2.1% | 2328 |
| PBYI@2012-10-19 | PBYI | 0.031% | 2.0% | 1951 |
| WFR@2004-01-02 | SUNE | 0.029% | 1.8% | 671 |
| ARVN@2018-09-27 | ARVN | -0.028% | -1.8% | 525 |
| OCN@2004-01-02 | OCN | -0.028% | -1.8% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2549% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00140 | 172.2% | -0.2413% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1596% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00101 | 146.0% | -0.1472% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1414% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1358% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00135 | 95.1% | -0.1283% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1244% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00061 | 199.7% | 0.1226% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1215% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.55% against 1.53%).
- Against the market: long side 0.78% a year (Sharpe 0.77), short side 0.79% (Sharpe 0.74; positive = its names lagged the market); long share 50%. Raw: long 8.62%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.28% | 0.30 | 0.34 |
| mid | 41% | 0.62% | 0.70 | 0.34 |
| high | 41% | 0.62% | 0.72 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.045% | 2.9% | 2468 |
| GME@2004-01-02 | GME | -0.039% | -2.6% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.034% | 2.2% | 1742 |
| TDSC@2004-01-02 | DDD | -0.031% | -2.0% | 2434 |
| PTCT@2013-06-20 | PTCT | 0.030% | 2.0% | 1826 |
| OSTK@2004-01-02 | OSTK | -0.030% | -2.0% | 2181 |
| AERI@2013-10-25 | AERI | 0.029% | 1.9% | 1723 |
| ASF@2004-01-02 | NSP | -0.028% | -1.9% | 2517 |
| SAGE@2014-07-18 | SAGE | -0.027% | -1.7% | 1638 |
| ARRY@2004-01-02 |  | -0.026% | -1.7% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00123 | 193.5% | -0.2386% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00136 | 172.2% | -0.2347% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1689% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1401% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1390% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00162 | 85.8% | -0.1387% | -0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00139 | 96.0% | -0.1333% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00047 | 281.1% | 0.1309% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00108 | 103.9% | -0.1118% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00079 | 140.1% | 0.1107% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.10 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **19,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
