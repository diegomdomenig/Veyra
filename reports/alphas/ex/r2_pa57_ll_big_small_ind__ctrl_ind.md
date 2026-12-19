# r2_pa57_ll_big_small_ind__ctrl_ind

Control (rx_stat_lagbeta_ind at decision-1 timing): every name, the industry's equal-weighted leave-one-out residual of t-1 plus overnight, same gamma fit.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.36 |
| Sharpe, net, traded one session later | -1.35 |
| Sharpe, net of the cost model ($100M) | -3.95 |
| annual return, net of 5 bps | -2.04% |
| daily turnover | 15.3% |
| cost-model cost a year | 5.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.44 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.44 |
| residual Sharpe after momentum and reversal | 0.58 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.48 |
| rank IC x 100 | 0.10 | 0.11 |
| IC t-stat | 1.72 | 1.76 |
| P&L t-stat, gross, unsmoothed | 1.08 | 1.33 |
| Sharpe, gross, best-net half-life | 0.09 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.38 | -1.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.41 | **0.58** | 0.00 | -0.07 | 0.04 |
| unsmoothed (h0) | 0.37 | 0.54 | -0.02 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.02 | -0.04 | 0.06 | -0.01 | 0.24 | 0.03 | 0.09 | 0.06 | -0.10 | -0.13 | -0.10 | -0.09 | 0.08 | 0.08 | -1.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.21 | 0.37 | -14.44% | 14.62% | 116.1% |
| 2 | -7.36 | 0.41 | -9.36% | 9.63% | 76.4% |
| 5 | -5.16 | 0.07 | -6.65% | 6.49% | 51.5% |
| 10 | -3.75 | 0.00 | -4.90% | 4.65% | 36.9% |
| 20 | -2.56 | 0.06 | -3.45% | 3.27% | 26.0% |
| 40 | -1.74 | 0.07 | -2.46% | 2.31% | 18.3% |
| 60 | -1.38 | 0.09 | -2.04% | 1.93% | 15.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.03 | -0.00 | 0.04 | -0.09 | -0.02 | -0.05 | -0.08 | 0.01 | 0.01 | 0.05 | -0.04 | -0.14 | 0.03 | 0.07 | 0.07 | -0.01 | -0.04 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -1.24 | -9.95 | -1.05 | -15.72 | 1.11 | -0.67 |
| 2013 | 0.06 | 0.65 | -8.70 | 0.58 | -15.31 | -0.35 | -2.26 |
| 2014 | 0.11 | 0.22 | -9.00 | 0.95 | -14.07 | -0.83 | -2.66 |
| 2015 | 0.14 | 0.94 | -7.14 | 1.39 | -12.02 | -0.56 | -1.65 |
| 2016 | -0.04 | -0.33 | -8.25 | -1.38 | -13.01 | 0.04 | -1.73 |
| 2017 | 0.28 | 0.80 | -7.33 | 1.15 | -14.14 | 0.53 | -1.00 |
| 2018 | -0.02 | 0.95 | -8.50 | 0.06 | -15.22 | 0.29 | -1.40 |
| 2019 | 0.18 | 1.54 | -7.03 | 1.92 | -12.62 | 0.77 | -0.90 |
| 2020 | 0.09 | 0.19 | -4.82 | 0.09 | -7.45 | 0.02 | -0.88 |
| 2021 | 0.29 | 0.59 | -6.70 | 0.70 | -11.49 | 0.05 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.41

- Top 1% of name-days: 38% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.60% against 0.52%).
- Against the market: long side 1.12% a year (Sharpe 0.97), short side -0.61% (Sharpe -0.52; positive = its names lagged the market); long share 221%. Raw: long 9.00%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.20% | 0.23 | 0.33 |
| mid | 25% | 0.13% | 0.15 | 0.33 |
| high | 36% | 0.18% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.043% | 8.3% | 1257 |
| PCG@2004-01-02 | PCG | -0.042% | -8.1% | 2517 |
| CWEI@2004-01-02 |  | -0.042% | -8.1% | 1340 |
| GCO@2004-01-02 | GCO | -0.039% | -7.6% | 2517 |
| SPPI@2004-01-02 | SPPI | -0.037% | -7.1% | 1465 |
| PTCT@2013-06-20 | PTCT | 0.036% | 7.0% | 1698 |
| SKYW@2004-01-02 | SKYW | 0.035% | 6.7% | 2517 |
| OXM@2004-01-02 | OXM | -0.034% | -6.6% | 2516 |
| MTW@2004-01-02 | MTW | 0.034% | 6.6% | 2410 |
| AMBC@2013-05-01 | AMBC | 0.034% | 6.5% | 1805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00182 | 170.8% | 0.3102% | 6.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 230.9% | 0.2301% | 4.5% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00375 | -57.4% | -0.2154% | -4.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00306 | 65.2% | -0.1993% | -3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00206 | 96.0% | -0.1977% | -3.8% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00313 | 60.8% | -0.1903% | -3.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00227 | 81.4% | -0.1846% | -3.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00229 | 69.6% | -0.1591% | -3.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00171 | 88.3% | 0.1511% | 2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1459% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -79% of the gross P&L (12% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.47% against 0.43%).
- Against the market: long side 0.57% a year (Sharpe 0.62), short side -0.13% (Sharpe -0.14; positive = its names lagged the market); long share 131%. Raw: long 8.45%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.12% | 0.14 | 0.33 |
| mid | 49% | 0.21% | 0.26 | 0.33 |
| high | 24% | 0.10% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.033% | -7.6% | 1338 |
| SPPI@2004-01-02 | SPPI | -0.029% | -6.8% | 1465 |
| PCG@2004-01-02 | PCG | -0.028% | -6.5% | 2517 |
| CIR@2004-01-02 | CIR | -0.028% | -6.5% | 2454 |
| ADPT@2014-06-25 | ADPT | -0.028% | -6.4% | 315 |
| CVI@2007-10-23 | CVI | -0.028% | -6.4% | 2517 |
| ERI@2014-09-22 | CZR | 0.027% | 6.3% | 1050 |
| ESI@2004-01-02 | ESI | -0.027% | -6.3% | 691 |
| CLVS@2011-11-16 | CLVS | -0.026% | -6.1% | 1784 |
| BONT@2004-01-02 | BONT | 0.026% | 6.1% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 230.9% | 0.2984% | 6.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1405% | 3.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00152 | 88.3% | 0.1342% | 3.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1282% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1267% | -2.9% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00201 | -62.3% | 0.1253% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 130.4% | -0.1239% | -2.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00126 | 96.0% | -0.1212% | -2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00106 | 114.4% | -0.1208% | -2.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00140 | 84.2% | -0.1177% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **86,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
