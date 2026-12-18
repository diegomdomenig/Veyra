# r2_ps14_liq_matched_horizon_rev__wz2_sq

-Z_2 to t-1 times slow**2.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.69 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 16.2% |
| cost-model cost a year | 4.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.60% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.82 | 0.49 |
| residual Sharpe after momentum and reversal | 0.64 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.76 |
| rank IC x 100 | 0.07 | 0.16 |
| IC t-stat | 0.59 | 0.95 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.50 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.68 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.64** | -0.04 | 0.71 | 0.84 |
| unsmoothed (h0) | 0.82 | 0.37 | -0.01 | 0.48 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.32 | -0.06 | -0.10 | 0.08 | 0.18 | -0.62 | -0.40 | -0.25 | -0.29 | 0.30 | 0.36 | 0.30 | 0.26 | -0.18 | 0.68 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.91 | 0.82 | -9.26% | 10.96% | 87.0% |
| 2 | -1.69 | 0.95 | -4.91% | 7.41% | 58.8% |
| 5 | -0.90 | 0.89 | -2.76% | 5.24% | 41.6% |
| 10 | -0.47 | 0.85 | -1.47% | 3.86% | 30.7% |
| 20 | -0.25 | 0.69 | -0.81% | 2.81% | 22.3% |
| 40 | -0.22 | 0.44 | -0.77% | 2.04% | 16.2% |
| 60 | -0.26 | 0.28 | -0.93% | 1.71% | 13.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.16 | 0.03 | -0.15 | -0.02 | 0.03 | 0.02 | -0.10 | -0.17 | 0.01 | 0.18 | 0.19 | 0.04 | -0.15 | -0.03 | 0.06 | 0.09 | 0.05 | 0.01 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.54 | -2.83 | 3.78 | -6.24 | 1.91 | 0.95 |
| 2013 | -0.02 | 2.02 | -4.59 | 1.47 | -10.17 | 0.55 | -0.69 |
| 2014 | 0.13 | 0.06 | -4.11 | -0.17 | -7.77 | -0.08 | -1.04 |
| 2015 | 0.30 | 0.76 | -3.31 | 1.04 | -6.38 | -1.44 | -2.07 |
| 2016 | -0.36 | -0.12 | -4.13 | 0.26 | -6.54 | 1.62 | 0.62 |
| 2017 | 0.07 | 1.10 | -3.35 | 1.07 | -7.08 | 0.24 | -0.70 |
| 2018 | 0.20 | 0.92 | -3.37 | 0.83 | -6.47 | -0.62 | -1.40 |
| 2019 | -0.38 | -0.13 | -3.96 | -1.05 | -7.71 | 2.07 | 1.23 |
| 2020 | 0.84 | 2.16 | 1.03 | 2.20 | 0.19 | 0.48 | 0.17 |
| 2021 | -0.59 | 0.55 | -1.69 | -0.41 | -4.45 | 0.77 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.80% against 2.75%).
- Against the market: long side 1.50% a year (Sharpe 0.95), short side 1.26% (Sharpe 0.64; positive = its names lagged the market); long share 54%. Raw: long 9.37%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.65% | 0.54 | 0.36 |
| mid | 37% | 1.01% | 0.86 | 0.32 |
| high | 40% | 1.09% | 0.91 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.033% | -1.2% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.028% | 1.0% | 2390 |
| COKE@2004-01-02 | COKE | -0.027% | -1.0% | 2517 |
| AMG@2004-01-02 | AMG | 0.025% | 0.9% | 2517 |
| FB@2012-05-18 | FB | 0.024% | 0.9% | 2162 |
| ASBC@2004-01-02 | ASB | 0.022% | 0.8% | 2517 |
| HYH@2014-11-03 | AVNS | 0.022% | 0.8% | 1552 |
| NPO@2004-01-02 | NPO | 0.022% | 0.8% | 2517 |
| PJC@2004-01-02 | PIPR | -0.021% | -0.8% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.021% | -0.8% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00034 | 281.1% | -0.0956% | -0.3% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00153 | -62.2% | -0.0949% | -0.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00061 | 146.0% | -0.0885% | -0.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00123 | 71.5% | 0.0877% | 0.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00105 | 82.0% | 0.0863% | 0.3% |  |
| 2019-06-27 | HHCw@2010-11-05 | HHC | 0.00207 | 41.8% | 0.0862% | 0.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00130 | 66.0% | 0.0861% | 0.3% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00173 | -48.7% | -0.0842% | -0.3% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00162 | 51.2% | -0.0829% | -0.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00047 | 172.2% | 0.0813% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 28% of the gross P&L (10% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.96% against 1.95%).
- Against the market: long side 0.86% a year (Sharpe 0.61), short side 1.09% (Sharpe 0.62; positive = its names lagged the market); long share 44%. Raw: long 8.74%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.89% | 0.87 | 0.37 |
| mid | 26% | 0.50% | 0.48 | 0.32 |
| high | 28% | 0.55% | 0.57 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | 0.026% | 1.3% | 2390 |
| KAMNA@2004-01-02 | KAMN | 0.025% | 1.3% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.024% | 1.2% | 1702 |
| FB@2012-05-18 | FB | 0.023% | 1.2% | 2162 |
| HYH@2014-11-03 | AVNS | 0.022% | 1.2% | 1552 |
| CVI@2007-10-23 | CVI | -0.022% | -1.1% | 2517 |
| SAH@2004-01-02 | SAH | 0.022% | 1.1% | 2517 |
| COKE@2004-01-02 | COKE | -0.021% | -1.1% | 2517 |
| GME@2004-01-02 | GME | -0.021% | -1.1% | 2285 |
| PJC@2004-01-02 | PIPR | -0.020% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00035 | 295.4% | 0.1042% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00036 | 230.9% | -0.0841% | -0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00027 | 281.1% | -0.0753% | -0.4% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00117 | -62.3% | -0.0730% | -0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00073 | 99.8% | 0.0724% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00067 | 103.9% | -0.0695% | -0.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00092 | -72.0% | -0.0662% | -0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00070 | 89.7% | -0.0632% | -0.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00084 | 74.3% | 0.0627% | 0.3% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00097 | 62.4% | 0.0607% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.06 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **10,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
