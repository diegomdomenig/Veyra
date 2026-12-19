# r2_pa36_slow_twins__ctrl_topw

Control: the same gap score against the 5 peers with the highest weekly residual correlation, no daily term.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.90% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.81 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.81 |
| residual Sharpe after momentum and reversal | 0.67 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.83 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.22 | 0.23 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.96 |
| Sharpe, gross, best-net half-life | 0.69 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.13 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.97 | **0.67** | -0.04 | 0.67 | 0.81 |
| unsmoothed (h0) | 0.97 | 0.80 | 0.00 | 0.69 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | -0.02 | -0.10 | 0.07 | 0.24 | -0.46 | -0.47 | -0.12 | -0.34 | 0.22 | 0.31 | 0.23 | 0.23 | -0.08 | 0.60 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.97 | -5.18% | 7.52% | 59.7% |
| 2 | -0.63 | 0.97 | -1.75% | 4.21% | 33.4% |
| 5 | -0.20 | 0.94 | -0.58% | 3.02% | 24.0% |
| 10 | 0.04 | 0.89 | 0.11% | 2.26% | 18.0% |
| 20 | 0.08 | 0.69 | 0.24% | 1.68% | 13.4% |
| 40 | -0.01 | 0.43 | -0.04% | 1.27% | 10.1% |
| 60 | -0.09 | 0.28 | -0.33% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.02 | -0.02 | -0.06 | -0.08 | -0.03 | -0.00 | 0.04 | 0.06 | 0.04 | 0.00 | -0.01 | -0.05 | -0.06 | 0.01 | -0.09 | -0.17 | -0.13 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.81 | -1.22 | 2.59 | -3.04 | 2.56 | 1.71 |
| 2013 | 0.25 | 1.67 | -2.14 | 2.46 | -4.26 | 0.20 | -0.93 |
| 2014 | -0.21 | 0.28 | -1.97 | -0.25 | -4.51 | -0.19 | -1.00 |
| 2015 | -0.09 | 0.16 | -2.17 | 0.36 | -4.06 | -0.86 | -1.55 |
| 2016 | -0.46 | 0.26 | -2.20 | -0.56 | -4.91 | 1.62 | 0.74 |
| 2017 | 0.32 | 1.63 | -1.42 | 1.47 | -4.11 | 0.63 | -0.30 |
| 2018 | 0.13 | 1.20 | -1.59 | 1.51 | -3.25 | -0.48 | -1.29 |
| 2019 | -0.47 | 0.35 | -1.93 | -0.70 | -5.05 | 1.66 | 0.87 |
| 2020 | 0.47 | 1.68 | 0.99 | 2.12 | 0.85 | 0.96 | 0.66 |
| 2021 | 0.06 | 1.55 | 0.17 | 1.18 | -1.36 | 1.18 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.97

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.70% against 2.70%).
- Against the market: long side 1.41% a year (Sharpe 1.00), short side 1.29% (Sharpe 0.86; positive = its names lagged the market); long share 52%. Raw: long 9.29%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.19% | 0.18 | 0.33 |
| mid | 53% | 1.43% | 1.28 | 0.33 |
| high | 40% | 1.08% | 0.88 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.040% | 1.5% | 1253 |
| CWEI@2004-01-02 |  | -0.030% | -1.1% | 1340 |
| INSM@2004-01-02 | INSM | 0.026% | 1.0% | 2033 |
| INSP@2004-01-02 | BCOR | -0.026% | -0.9% | 2517 |
| MTW@2004-01-02 | MTW | 0.025% | 0.9% | 2397 |
| UNFI@2004-01-02 | UNFI | -0.024% | -0.9% | 2495 |
| MOH@2004-01-02 | MOH | 0.024% | 0.9% | 2499 |
| MXWL@2004-01-02 | MXWL | -0.024% | -0.9% | 883 |
| LYV@2005-12-22 | LYV | 0.024% | 0.9% | 2517 |
| CNC@2004-01-02 | CNC | 0.024% | 0.9% | 2506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1770% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1642% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00130 | 108.0% | -0.1399% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1379% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00079 | 172.2% | 0.1361% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1220% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1191% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1103% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00063 | 170.8% | 0.1079% | 0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00124 | 87.0% | 0.1076% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.58% against 2.59%).
- Against the market: long side 1.31% a year (Sharpe 0.99), short side 1.29% (Sharpe 0.87; positive = its names lagged the market); long share 50%. Raw: long 9.19%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.53% | 0.49 | 0.34 |
| mid | 46% | 1.20% | 1.09 | 0.33 |
| high | 33% | 0.86% | 0.76 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -1.7% | 2272 |
| CWEI@2004-01-02 |  | -0.037% | -1.4% | 1338 |
| MGNX@2013-10-10 | MGNX | 0.034% | 1.3% | 1249 |
| MXWL@2004-01-02 | MXWL | -0.032% | -1.2% | 879 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.0% | 2390 |
| TEX@2004-01-02 | TEX | 0.027% | 1.0% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.027% | 1.0% | 1400 |
| BZH@2004-01-02 | BZH | 0.024% | 0.9% | 2267 |
| CHRS@2014-11-06 | CHRS | 0.024% | 0.9% | 1215 |
| CLF@2004-01-02 | CLF | -0.024% | -0.9% | 2201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1317% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1297% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00121 | 99.8% | 0.1212% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1204% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00065 | 171.6% | 0.1118% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00130 | 81.1% | -0.1054% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00085 | 119.6% | 0.1022% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00079 | 121.7% | 0.0960% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00089 | 108.0% | -0.0959% | -0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00098 | 95.9% | 0.0945% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.03 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **78,143**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
