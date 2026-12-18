# r2_ps14_liq_matched_horizon_rev__wz2

-Z_2 to t-1 times slow: the 2-day reversal leaned toward quiet, low-turnover names.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 21.7% |
| cost-model cost a year | 6.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.96% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.79 | 0.49 |
| residual Sharpe after momentum and reversal | 0.61 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.76 |
| rank IC x 100 | 0.07 | 0.16 |
| IC t-stat | 0.50 | 0.91 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.48 |
| Sharpe, gross, best-net half-life | 0.65 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.10 |
| best-net half-life | 20 | 40 |
| style R² | 0.63 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.93 | **0.61** | -0.04 | 0.78 | 0.86 |
| unsmoothed (h0) | 0.79 | 0.30 | -0.02 | 0.54 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | -0.01 | -0.10 | 0.08 | 0.22 | -0.44 | -0.55 | -0.15 | -0.30 | 0.23 | 0.32 | 0.25 | 0.23 | -0.10 | 0.63 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.59 | 0.79 | -9.45% | 11.26% | 89.4% |
| 2 | -1.46 | 0.93 | -4.61% | 7.29% | 57.8% |
| 5 | -0.74 | 0.88 | -2.44% | 5.10% | 40.5% |
| 10 | -0.36 | 0.83 | -1.21% | 3.76% | 29.8% |
| 20 | -0.19 | 0.65 | -0.67% | 2.73% | 21.7% |
| 40 | -0.20 | 0.39 | -0.77% | 1.99% | 15.8% |
| 60 | -0.25 | 0.24 | -0.99% | 1.68% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.16 | 0.02 | -0.16 | -0.02 | 0.03 | 0.02 | -0.11 | -0.19 | 0.01 | 0.17 | 0.19 | 0.03 | -0.16 | -0.03 | 0.06 | 0.08 | 0.05 | 0.02 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.60 | -2.39 | 3.72 | -5.79 | 2.10 | 0.78 |
| 2013 | -0.01 | 2.05 | -4.03 | 1.40 | -9.41 | 0.72 | -0.98 |
| 2014 | 0.05 | -0.02 | -3.79 | -0.40 | -7.46 | -0.29 | -1.41 |
| 2015 | 0.26 | 0.63 | -3.00 | 0.80 | -5.94 | -1.15 | -2.07 |
| 2016 | -0.39 | -0.11 | -3.78 | 0.24 | -6.05 | 1.38 | 0.11 |
| 2017 | 0.06 | 1.02 | -3.09 | 0.90 | -6.81 | 0.62 | -0.67 |
| 2018 | 0.22 | 1.00 | -3.00 | 0.97 | -5.94 | -0.17 | -1.31 |
| 2019 | -0.44 | -0.27 | -3.77 | -1.05 | -7.31 | 2.14 | 0.95 |
| 2020 | 0.93 | 2.19 | 1.17 | 2.25 | 0.38 | 0.96 | 0.58 |
| 2021 | -0.59 | 0.53 | -1.46 | -0.44 | -4.08 | 1.14 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.93

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.98% against 2.93%).
- Against the market: long side 1.58% a year (Sharpe 0.97), short side 1.35% (Sharpe 0.72; positive = its names lagged the market); long share 54%. Raw: long 9.46%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.66% | 0.52 | 0.36 |
| mid | 38% | 1.12% | 0.89 | 0.32 |
| high | 39% | 1.15% | 0.89 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.031% | -1.1% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.9% | 2390 |
| COKE@2004-01-02 | COKE | -0.026% | -0.9% | 2517 |
| AMG@2004-01-02 | AMG | 0.025% | 0.8% | 2517 |
| FB@2012-05-18 | FB | 0.024% | 0.8% | 2162 |
| HYH@2014-11-03 | AVNS | 0.023% | 0.8% | 1552 |
| NPO@2004-01-02 | NPO | 0.022% | 0.7% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.021% | -0.7% | 1471 |
| ASBC@2004-01-02 | ASB | 0.021% | 0.7% | 2517 |
| FLT@2010-12-15 | FLT | 0.021% | 0.7% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00046 | 281.1% | -0.1283% | -0.4% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00172 | -62.2% | -0.1068% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00057 | 171.6% | 0.0971% | 0.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00122 | 71.6% | -0.0874% | -0.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00051 | 172.2% | 0.0870% | 0.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00121 | 71.5% | 0.0866% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00071 | 119.6% | 0.0849% | 0.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00129 | 66.0% | 0.0849% | 0.3% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00134 | -62.3% | -0.0832% | -0.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00057 | 146.0% | -0.0831% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.09% against 2.06%).
- Against the market: long side 0.88% a year (Sharpe 0.63), short side 1.19% (Sharpe 0.70; positive = its names lagged the market); long share 43%. Raw: long 8.76%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.86% | 0.80 | 0.36 |
| mid | 29% | 0.60% | 0.53 | 0.32 |
| high | 29% | 0.60% | 0.57 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.032% | -1.6% | 2285 |
| HOLI@2008-08-01 | HOLI | 0.026% | 1.3% | 2390 |
| CSTM@2013-05-23 | CSTM | 0.026% | 1.2% | 1702 |
| KAMNA@2004-01-02 | KAMN | 0.025% | 1.2% | 2517 |
| SAH@2004-01-02 | SAH | 0.023% | 1.1% | 2517 |
| FB@2012-05-18 | FB | 0.023% | 1.1% | 2162 |
| HYH@2014-11-03 | AVNS | 0.023% | 1.1% | 1552 |
| COKE@2004-01-02 | COKE | -0.021% | -1.0% | 2517 |
| AMBC@2013-05-01 | AMBC | -0.020% | -1.0% | 1932 |
| CVI@2007-10-23 | CVI | -0.020% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1245% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00035 | 281.1% | -0.0977% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00052 | 171.6% | 0.0893% | 0.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00121 | -72.0% | -0.0871% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00086 | 99.8% | 0.0861% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00036 | 230.9% | -0.0837% | -0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00094 | -87.3% | -0.0823% | -0.4% | yes |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00090 | 89.7% | -0.0808% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00076 | 103.9% | -0.0786% | -0.4% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00125 | -62.3% | -0.0781% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.06 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **10,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
