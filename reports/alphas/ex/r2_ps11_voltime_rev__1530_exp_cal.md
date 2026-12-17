# r2_ps11_voltime_rev__1530_exp_cal

Calendar control for __1530_exp: each day weighted 0.5**(sessions since / 3).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.50 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.92 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 13.8% |
| cost-model cost a year | 4.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 1.39% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.62 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.83 | 0.53 |
| residual Sharpe after momentum and reversal | 0.50 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.66 |
| rank IC x 100 | 0.41 | 0.49 |
| IC t-stat | 2.29 | 2.31 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.58 |
| Sharpe, gross, best-net half-life | 0.79 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.14 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.50** | -0.06 | 0.99 | 0.82 |
| unsmoothed (h0) | 0.83 | 0.36 | 0.00 | 0.91 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.39 | 0.05 | -0.12 | 0.06 | 0.24 | -0.28 | -0.65 | -0.06 | -0.28 | 0.14 | 0.27 | 0.17 | 0.07 | -0.04 | 0.62 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.83 | -4.12% | 7.25% | 57.5% |
| 2 | -0.02 | 0.87 | -0.09% | 3.42% | 27.1% |
| 5 | 0.20 | 0.84 | 0.82% | 2.33% | 18.5% |
| 10 | 0.29 | 0.79 | 1.17% | 1.74% | 13.8% |
| 20 | 0.21 | 0.58 | 0.85% | 1.30% | 10.3% |
| 40 | 0.02 | 0.30 | 0.09% | 0.99% | 7.8% |
| 60 | -0.09 | 0.15 | -0.41% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.06 | 0.06 | 0.01 | -0.11 | -0.06 | -0.01 | -0.02 | -0.07 | -0.06 | 0.06 | 0.12 | 0.07 | -0.02 | -0.12 | -0.08 | -0.02 | -0.04 | -0.07 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 2.11 | 0.10 | 1.92 | -2.28 | 2.23 | 1.36 |
| 2013 | 0.25 | 0.89 | -1.41 | 0.85 | -3.97 | 0.02 | -1.01 |
| 2014 | 0.37 | -0.25 | -1.60 | -0.15 | -2.98 | -0.73 | -1.38 |
| 2015 | 0.27 | -0.01 | -1.28 | 0.35 | -2.37 | -0.53 | -1.13 |
| 2016 | 0.57 | 0.99 | -0.37 | 1.27 | -1.34 | 1.70 | 0.99 |
| 2017 | 0.79 | 1.24 | -0.54 | 1.16 | -2.67 | 1.00 | 0.13 |
| 2018 | 0.50 | 1.61 | -0.11 | 2.05 | -1.45 | 0.32 | -0.47 |
| 2019 | -0.11 | 0.22 | -1.21 | -0.53 | -3.38 | 1.79 | 1.05 |
| 2020 | 1.18 | 1.88 | 1.50 | 1.85 | 1.04 | 1.36 | 1.13 |
| 2021 | 0.10 | 0.63 | -0.09 | 0.28 | -1.18 | 1.16 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.67% against 3.58%).
- Against the market: long side 1.94% a year (Sharpe 0.88), short side 1.63% (Sharpe 0.81; positive = its names lagged the market); long share 54%. Raw: long 9.79%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.14% | 0.78 | 0.33 |
| mid | 39% | 1.39% | 0.89 | 0.34 |
| high | 29% | 1.05% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -1.2% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.032% | -0.9% | 2014 |
| INSM@2004-01-02 | INSM | 0.032% | 0.9% | 2055 |
| OSTK@2004-01-02 | OSTK | -0.029% | -0.8% | 2181 |
| CWEI@2004-01-02 |  | -0.029% | -0.8% | 1340 |
| GCO@2004-01-02 | GCO | 0.029% | 0.8% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.027% | -0.7% | 545 |
| AMC@2013-12-18 | AMC | -0.026% | -0.7% | 1491 |
| VECO@2004-01-02 | VECO | 0.024% | 0.7% | 2517 |
| PCR@2004-01-02 | TPC | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00106 | 281.1% | -0.2973% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00141 | 134.8% | -0.1902% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1622% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1483% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1450% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00063 | 229.0% | -0.1437% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1428% | -0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00125 | 112.4% | -0.1401% | -0.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00156 | 87.0% | 0.1361% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1322% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.46% against 3.37%).
- Against the market: long side 1.45% a year (Sharpe 0.67), short side 1.92% (Sharpe 0.96; positive = its names lagged the market); long share 43%. Raw: long 9.31%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.88% | 1.26 | 0.34 |
| mid | 30% | 1.03% | 0.64 | 0.34 |
| high | 14% | 0.46% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -1.6% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.038% | -1.1% | 2013 |
| CWEI@2004-01-02 |  | -0.034% | -1.0% | 1336 |
| GCO@2004-01-02 | GCO | 0.033% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.029% | -0.9% | 545 |
| KOP@2006-02-01 | KOP | 0.027% | 0.8% | 2496 |
| OSTK@2004-01-02 | OSTK | -0.026% | -0.8% | 2180 |
| AMC@2013-12-18 | AMC | -0.026% | -0.8% | 1491 |
| STRP@2013-08-01 |  | -0.026% | -0.8% | 564 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.7% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00089 | 281.1% | -0.2514% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00182 | 95.2% | -0.1734% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1687% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00123 | 134.8% | -0.1662% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1624% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1422% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1231% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1215% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1144% | 0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00084 | 130.0% | -0.1088% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.22 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **4,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
