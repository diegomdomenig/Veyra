# r2_ma16_foreign_overnight_gap__ems

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: EM-stress form: joint exposures to EEM - EFA and EMB - IEF (purged) times their overnight shocks, orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.45 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.29 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 12% / 16% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.46 |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -2.92 |
| annual return, net of 5 bps | -2.22% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.35 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.50 | 0.03 |
| residual Sharpe after momentum and reversal | 0.45 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.38 |
| rank IC x 100 | -0.11 | -0.02 |
| IC t-stat | -1.09 | -0.12 |
| P&L t-stat, gross, unsmoothed | -1.70 | 0.09 |
| Sharpe, gross, best-net half-life | 0.07 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 | -0.90 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.28 | **0.45** | -0.09 | -0.05 | 0.05 |
| unsmoothed (h0) | -0.50 | -0.47 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.06 | -0.12 | 0.06 | -0.05 | -0.06 | -0.28 | 0.05 | -0.28 | 0.01 | 0.15 | 0.18 | 0.12 | 0.15 | -0.19 | 0.14 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.54 | -0.50 | -15.82% | 14.68% | 116.5% |
| 2 | -5.45 | -0.18 | -10.45% | 9.87% | 78.4% |
| 5 | -3.45 | 0.20 | -6.61% | 6.74% | 53.5% |
| 10 | -2.46 | 0.28 | -4.71% | 4.98% | 39.5% |
| 20 | -1.86 | 0.16 | -3.60% | 3.66% | 29.0% |
| 40 | -1.34 | 0.09 | -2.63% | 2.56% | 20.4% |
| 60 | -1.11 | 0.07 | -2.22% | 2.11% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | 0.03 | 0.11 | 0.05 | -0.03 | 0.05 | 0.07 | -0.08 | 0.04 | 0.04 | -0.10 | -0.01 | 0.06 | 0.07 | 0.06 | -0.00 | 0.13 | 0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.93 | -3.43 | -1.09 | -12.14 | 0.14 | -1.84 |
| 2013 | 0.01 | -1.04 | -7.11 | 0.04 | -13.74 | 0.70 | -2.31 |
| 2014 | 0.06 | 1.98 | -2.80 | 0.02 | -13.33 | 0.98 | -0.71 |
| 2015 | 0.19 | -0.46 | -3.42 | 0.14 | -6.42 | -0.26 | -1.90 |
| 2016 | -0.35 | 0.58 | -0.77 | -1.20 | -7.37 | 0.17 | -0.37 |
| 2017 | -0.29 | -0.90 | -4.06 | -1.45 | -12.03 | -0.85 | -1.57 |
| 2018 | -0.05 | 0.34 | -2.47 | -0.46 | -10.48 | 0.07 | -0.92 |
| 2019 | 0.30 | 0.69 | -3.19 | 0.50 | -9.26 | 0.55 | -0.85 |
| 2020 | -0.07 | 0.39 | -1.43 | -0.08 | -5.20 | -0.68 | -1.61 |
| 2021 | -0.70 | 0.27 | -2.05 | -1.53 | -8.75 | 0.65 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.28

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.55% against 0.52%).
- Against the market: long side 0.73% a year (Sharpe 0.55), short side -0.21% (Sharpe -0.17; positive = its names lagged the market); long share 139%. Raw: long 8.59%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.09% | 0.09 | 0.30 |
| mid | 40% | 0.21% | 0.22 | 0.33 |
| high | 43% | 0.22% | 0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | -0.059% | -11.3% | 273 |
| CEDC@2004-01-02 | CEDC | 0.041% | 7.9% | 20 |
| PBF@2012-12-13 | PBF | 0.029% | 5.6% | 1658 |
| SUM@2015-03-12 | SUM | -0.028% | -5.5% | 1152 |
| BBBY@2004-01-02 | BBBY | 0.027% | 5.2% | 2496 |
| OMI@2004-01-02 | OMI | -0.027% | -5.2% | 2367 |
| SIG@2004-11-16 | SIG | 0.027% | 5.1% | 2517 |
| AMC@2013-12-18 | AMC | 0.026% | 4.9% | 1173 |
| DVN@2004-01-02 | DVN | 0.025% | 4.8% | 2517 |
| OIS@2004-01-02 | OIS | 0.024% | 4.7% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01506 | 22.5% | 0.3395% | 6.5% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.01245 | -20.0% | -0.2489% | -4.8% |  |
| 2012-04-03 | CEDC@2004-01-02 | CEDC | -0.03843 | -5.4% | 0.2089% | 4.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00493 | -41.2% | 0.2032% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1988% | -3.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00149 | 112.2% | -0.1676% | -3.2% |  |
| 2014-09-09 | BNNY@2012-03-28 | BNNY | 0.00424 | 37.6% | 0.1592% | 3.1% |  |
| 2020-02-07 | CCS@2014-06-18 | CCS | -0.01320 | 11.9% | -0.1576% | -3.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00403 | 37.8% | 0.1521% | 2.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00167 | -84.5% | 0.1409% | 2.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -0.89% against -0.89%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.93% (Sharpe -0.76; positive = its names lagged the market); long share -4%. Raw: long 7.92%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | -0.40% | -0.44 | 0.30 |
| mid | 23% | -0.21% | -0.25 | 0.33 |
| high | 32% | -0.28% | -0.30 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.036% | 4.0% | 1551 |
| LCC@2005-09-27 | AAL | -0.027% | 3.0% | 2516 |
| ABD@2005-08-17 | ACCO | 0.026% | -2.9% | 2454 |
| PLT@2004-01-02 | POLY | 0.025% | -2.9% | 2517 |
| IIVI@2004-01-02 | IIVI | -0.025% | 2.8% | 2517 |
| TSE@2014-06-12 | TSE | -0.024% | 2.7% | 1152 |
| XHR@2015-02-04 | XHR | 0.023% | -2.5% | 1173 |
| COF@2004-01-02 | COF | 0.022% | -2.5% | 2517 |
| MPCw@2011-06-23 | MPC | -0.022% | 2.5% | 2076 |
| ERI@2014-09-22 | CZR | 0.022% | -2.5% | 858 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00133 | 171.6% | -0.2284% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00197 | 95.2% | -0.1873% | 2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1228% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00114 | 92.7% | -0.1061% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00083 | 124.5% | 0.1037% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00068 | 145.0% | 0.0985% | -1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00108 | -89.9% | 0.0970% | -1.1% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00080 | 120.1% | -0.0961% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00070 | 130.0% | -0.0916% | 1.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00103 | 88.3% | 0.0907% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.08 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **33,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
