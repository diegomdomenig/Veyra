# r2_pa5_two_level_resid__e5

Control: minus the 5-session sum of the whole PCA residual over its sd (no split), same engine and guards, names in a cluster.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.92 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.14 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 13.3% |
| cost-model cost a year | 4.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.01% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.94 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.94 |
| residual Sharpe after momentum and reversal | 0.92 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.98 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.04 | 0.21 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.03 |
| Sharpe, gross, best-net half-life | 0.84 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.09 | **0.92** | -0.12 | 0.56 | 0.61 |
| unsmoothed (h0) | 1.01 | 0.71 | -0.01 | 0.64 | 0.81 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | -0.03 | -0.10 | 0.08 | 0.26 | -0.47 | -0.47 | -0.11 | -0.33 | 0.21 | 0.31 | 0.20 | 0.23 | -0.09 | 0.60 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 1.01 | -4.95% | 7.41% | 58.8% |
| 2 | -0.56 | 1.08 | -1.51% | 4.16% | 33.0% |
| 5 | -0.07 | 1.09 | -0.19% | 2.99% | 23.7% |
| 10 | 0.19 | 1.06 | 0.56% | 2.25% | 17.9% |
| 20 | 0.21 | 0.84 | 0.65% | 1.67% | 13.3% |
| 40 | 0.10 | 0.55 | 0.32% | 1.26% | 10.0% |
| 60 | -0.00 | 0.38 | -0.02% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.06 | -0.00 | -0.03 | -0.05 | 0.01 | 0.04 | 0.08 | 0.06 | 0.06 | 0.01 | -0.01 | -0.07 | -0.08 | -0.05 | -0.13 | -0.21 | -0.16 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.90 | -0.09 | 2.95 | -2.86 | 2.21 | 1.35 |
| 2013 | 0.11 | 0.78 | -1.59 | 2.03 | -4.55 | 0.21 | -0.84 |
| 2014 | -0.12 | 1.54 | -0.31 | 0.32 | -4.33 | 0.85 | -0.15 |
| 2015 | -0.02 | 0.40 | -1.29 | 0.90 | -3.88 | -0.62 | -1.37 |
| 2016 | -0.43 | 1.73 | -0.07 | -0.18 | -4.58 | 2.18 | 1.30 |
| 2017 | 0.44 | 1.10 | -1.14 | 2.05 | -4.20 | 0.69 | -0.33 |
| 2018 | 0.15 | 0.39 | -1.51 | 1.69 | -3.33 | -0.79 | -1.61 |
| 2019 | -0.60 | 0.93 | -0.87 | -0.80 | -5.77 | 1.52 | 0.71 |
| 2020 | 0.21 | 1.43 | 0.94 | 1.76 | 0.58 | 1.22 | 0.93 |
| 2021 | -0.02 | 2.01 | 0.95 | 1.19 | -1.45 | 1.27 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.09

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.11% against 3.05%).
- Against the market: long side 1.66% a year (Sharpe 1.12), short side 1.40% (Sharpe 0.98; positive = its names lagged the market); long share 54%. Raw: long 9.53%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.38% | 0.36 | 0.33 |
| mid | 46% | 1.39% | 1.21 | 0.33 |
| high | 42% | 1.28% | 1.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 1.3% | 1994 |
| GLNG@2004-01-02 | GLNG | 0.031% | 1.0% | 2506 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.0% | 1471 |
| MTW@2004-01-02 | MTW | 0.028% | 0.9% | 2328 |
| BTE@2006-03-27 | BTE | -0.027% | -0.9% | 943 |
| TGI@2004-01-02 | TGI | 0.027% | 0.9% | 2517 |
| PCG@2004-01-02 | PCG | 0.025% | 0.8% | 2463 |
| TDSC@2004-01-02 | DDD | -0.025% | -0.8% | 2390 |
| INGN@2014-02-14 | INGN | -0.024% | -0.8% | 1552 |
| DSW@2005-06-29 | DBI | 0.024% | 0.8% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1841% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00152 | 112.4% | -0.1704% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00148 | 109.7% | 0.1623% | 0.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00200 | 74.6% | 0.1492% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1409% | 0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00174 | -75.9% | 0.1322% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00133 | 95.9% | 0.1277% | 0.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1266% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1216% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1215% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.72% against 2.70%).
- Against the market: long side 1.43% a year (Sharpe 1.01), short side 1.28% (Sharpe 0.94; positive = its names lagged the market); long share 53%. Raw: long 9.31%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.51% | 0.49 | 0.33 |
| mid | 43% | 1.15% | 0.98 | 0.33 |
| high | 39% | 1.04% | 0.92 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.031% | -1.2% | 1338 |
| SGMS@2004-01-02 | SGMS | -0.030% | -1.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 1.0% | 1461 |
| MXWL@2004-01-02 | MXWL | -0.027% | -1.0% | 880 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.0% | 1448 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.0% | 2369 |
| TEX@2004-01-02 | TEX | 0.026% | 1.0% | 2517 |
| MTW@2004-01-02 | MTW | 0.026% | 1.0% | 2328 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2475 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 1989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1452% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00062 | 193.5% | 0.1206% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00071 | 168.1% | 0.1201% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00106 | 109.7% | 0.1167% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1147% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00082 | 134.8% | -0.1109% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00075 | 145.0% | 0.1085% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1077% | -0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00125 | 81.1% | -0.1015% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1013% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.02 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **5,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
