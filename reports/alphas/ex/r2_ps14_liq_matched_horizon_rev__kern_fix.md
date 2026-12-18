# r2_ps14_liq_matched_horizon_rev__kern_fix

Control for __kern: the same truncated kernel with one half-life for every name (sqrt 5 = 2.24 sessions, the geometric middle of 1 and 5), to t-1.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.45 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.91 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 15.7% |
| cost-model cost a year | 4.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / 1.34% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.67 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.64 |
| residual Sharpe after momentum and reversal | 0.45 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.70 |
| rank IC x 100 | 0.07 | 0.17 |
| IC t-stat | 0.45 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.76 |
| Sharpe, gross, best-net half-life | 0.76 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.10 |
| best-net half-life | 10 | 10 |
| style R² | 0.59 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.45** | -0.07 | 0.94 | 0.85 |
| unsmoothed (h0) | 0.85 | 0.38 | -0.02 | 0.93 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.03 | -0.11 | 0.07 | 0.26 | -0.30 | -0.59 | -0.06 | -0.30 | 0.17 | 0.28 | 0.19 | 0.20 | -0.03 | 0.59 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.85 | -5.33% | 8.23% | 65.3% |
| 2 | -0.24 | 0.86 | -0.90% | 3.96% | 31.4% |
| 5 | 0.06 | 0.82 | 0.22% | 2.68% | 21.2% |
| 10 | 0.18 | 0.76 | 0.71% | 1.98% | 15.7% |
| 20 | 0.12 | 0.55 | 0.49% | 1.46% | 11.6% |
| 40 | -0.04 | 0.27 | -0.18% | 1.11% | 8.8% |
| 60 | -0.15 | 0.12 | -0.67% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | 0.05 | -0.13 | -0.06 | 0.01 | -0.05 | -0.05 | -0.10 | 0.04 | 0.14 | 0.09 | 0.00 | -0.12 | -0.06 | 0.00 | -0.01 | -0.01 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.06 | -0.28 | 3.15 | -1.94 | 2.07 | 1.11 |
| 2013 | 0.18 | 1.15 | -1.58 | 1.69 | -4.20 | 0.02 | -1.14 |
| 2014 | -0.25 | -0.22 | -1.85 | -0.83 | -4.47 | -0.62 | -1.36 |
| 2015 | -0.04 | -0.02 | -1.51 | 0.43 | -2.87 | -0.66 | -1.32 |
| 2016 | -0.36 | 0.31 | -1.36 | -0.08 | -3.61 | 1.46 | 0.65 |
| 2017 | 0.28 | 1.30 | -0.71 | 1.04 | -3.34 | 1.02 | 0.06 |
| 2018 | 0.28 | 1.25 | -0.77 | 1.73 | -2.27 | 0.20 | -0.70 |
| 2019 | -0.56 | 0.42 | -1.29 | -0.54 | -4.12 | 1.94 | 1.11 |
| 2020 | 0.85 | 1.88 | 1.40 | 2.21 | 1.21 | 1.26 | 0.99 |
| 2021 | -0.19 | 0.84 | -0.07 | 0.21 | -1.69 | 1.27 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.38% against 3.31%).
- Against the market: long side 1.80% a year (Sharpe 0.88), short side 1.50% (Sharpe 0.80; positive = its names lagged the market); long share 55%. Raw: long 9.68%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.56% | 0.42 | 0.33 |
| mid | 44% | 1.46% | 0.98 | 0.34 |
| high | 39% | 1.28% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -1.1% | 2285 |
| INSM@2004-01-02 | INSM | 0.032% | 1.0% | 2055 |
| ICPT@2012-10-11 | ICPT | -0.026% | -0.8% | 2014 |
| CWEI@2004-01-02 |  | -0.025% | -0.8% | 1340 |
| PCR@2004-01-02 | TPC | 0.024% | 0.7% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.024% | -0.7% | 545 |
| VECO@2004-01-02 | VECO | 0.024% | 0.7% | 2517 |
| GCO@2004-01-02 | GCO | 0.023% | 0.7% | 2517 |
| PCG@2004-01-02 | PCG | 0.023% | 0.7% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.023% | -0.7% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2982% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00110 | 171.6% | 0.1893% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00140 | 134.8% | -0.1892% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1520% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1501% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00073 | 199.7% | -0.1466% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00127 | 112.4% | -0.1427% | -0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00162 | 87.0% | 0.1410% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1396% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1353% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.18% against 3.15%).
- Against the market: long side 1.58% a year (Sharpe 0.81), short side 1.57% (Sharpe 0.87; positive = its names lagged the market); long share 50%. Raw: long 9.46%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.87% | 0.66 | 0.34 |
| mid | 40% | 1.25% | 0.83 | 0.34 |
| high | 33% | 1.03% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -2.2% | 2285 |
| GCO@2004-01-02 | GCO | 0.030% | 1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.028% | 0.9% | 2054 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.9% | 901 |
| CWEI@2004-01-02 |  | -0.028% | -0.9% | 1338 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.9% | 1702 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.9% | 2013 |
| CHRS@2014-11-06 | CHRS | 0.027% | 0.8% | 1491 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.8% | 2390 |
| SLCA@2012-02-01 | SLCA | 0.026% | 0.8% | 1740 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2373% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1654% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1549% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1417% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1405% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1247% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1181% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1134% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1067% | 0.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00109 | 92.7% | -0.1010% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.04 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **12,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
