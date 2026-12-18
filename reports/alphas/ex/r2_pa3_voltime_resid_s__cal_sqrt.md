# r2_pa3_voltime_resid_s__cal_sqrt

__cal (EWMA half-life 10 of the daily PCA residual over sd) with each day's residual x (Vbar / dv)^0.5.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.93 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.27 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.93% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.27 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 1.03 | 0.93 |
| residual Sharpe after momentum and reversal | 0.93 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.26 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.36 | 0.36 |
| P&L t-stat, gross, unsmoothed | 2.50 | 2.42 |
| Sharpe, gross, best-net half-life | 1.23 | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.78 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.24 | **0.93** | 0.09 | 0.20 | 0.25 |
| unsmoothed (h0) | 1.03 | 0.58 | 0.09 | 0.46 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.21 | 0.16 | -0.08 | 0.03 | 0.22 | 0.28 | -0.36 | 0.14 | -0.13 | -0.06 | 0.01 | -0.02 | -0.03 | 0.12 | 0.27 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 1.03 | -2.31% | 4.38% | 34.8% |
| 2 | 0.04 | 1.14 | 0.08% | 1.95% | 15.5% |
| 5 | 0.36 | 1.22 | 0.65% | 1.34% | 10.6% |
| 10 | 0.49 | 1.23 | 0.86% | 1.04% | 8.3% |
| 20 | 0.60 | 1.24 | 1.01% | 0.84% | 6.7% |
| 40 | 0.66 | 1.23 | 1.09% | 0.70% | 5.5% |
| 60 | 0.65 | 1.18 | 1.09% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.08 | 0.10 | 0.08 | 0.09 | 0.12 | 0.11 | 0.12 | 0.10 | 0.13 | 0.17 | 0.14 | 0.14 | 0.09 | 0.09 | 0.07 | 0.06 | 0.03 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 2.18 | 1.23 | 1.56 | -2.73 | 2.74 | 1.92 |
| 2013 | 0.16 | 1.53 | 0.40 | 1.42 | -3.30 | 1.42 | 0.53 |
| 2014 | 0.06 | 0.07 | -0.68 | 0.40 | -2.74 | 0.26 | -0.39 |
| 2015 | 0.15 | -0.85 | -1.68 | 1.43 | -2.29 | -1.06 | -1.71 |
| 2016 | -0.36 | 0.71 | -0.07 | -0.51 | -3.92 | 0.43 | -0.23 |
| 2017 | 0.28 | 2.63 | 1.82 | 1.93 | -2.08 | 2.69 | 2.03 |
| 2018 | 0.15 | -0.06 | -0.84 | 2.21 | -1.14 | -0.35 | -1.00 |
| 2019 | -0.46 | 1.90 | 1.04 | -0.52 | -4.11 | 2.29 | 1.56 |
| 2020 | 0.23 | 1.91 | 1.56 | 1.59 | 0.75 | 1.75 | 1.41 |
| 2021 | 0.14 | 2.44 | 1.87 | 1.99 | 0.02 | 2.38 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.24

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.08% against 2.10%).
- Against the market: long side 1.10% a year (Sharpe 1.13), short side 1.01% (Sharpe 1.15; positive = its names lagged the market); long share 52%. Raw: long 8.96%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.86% | 1.04 | 0.34 |
| mid | 33% | 0.68% | 0.80 | 0.33 |
| high | 26% | 0.55% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.049% | 2.3% | 868 |
| PBYI@2012-10-19 | PBYI | -0.039% | -1.9% | 1912 |
| MRNA@2018-12-07 | MRNA | 0.039% | 1.9% | 486 |
| IMMU@2004-01-02 |  | 0.034% | 1.6% | 887 |
| TGI@2004-01-02 | TGI | 0.029% | 1.4% | 2517 |
| HOME@2016-08-04 | HOME | 0.026% | 1.3% | 585 |
| TRUP@2014-07-18 | TRUP | -0.026% | -1.2% | 907 |
| PTLA@2013-05-22 |  | -0.026% | -1.2% | 1398 |
| OCN@2004-01-02 | OCN | 0.024% | 1.1% | 1086 |
| HUBS@2014-10-09 | HUBS | 0.024% | 1.1% | 1535 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3204% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1780% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1717% | -0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00170 | 95.9% | 0.1629% | 0.8% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00242 | 62.5% | 0.1511% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1445% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1395% | -0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00083 | 168.1% | 0.1390% | 0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1195% | -0.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00193 | 59.9% | 0.1154% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.31% against 2.32%).
- Against the market: long side 1.24% a year (Sharpe 1.02), short side 1.09% (Sharpe 0.95; positive = its names lagged the market); long share 53%. Raw: long 9.12%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.60% | 0.64 | 0.33 |
| mid | 41% | 0.95% | 0.91 | 0.33 |
| high | 34% | 0.78% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 1.7% | 2011 |
| TLRY@2018-07-19 | TLRY | 0.029% | 1.2% | 549 |
| MXWL@2004-01-02 | MXWL | -0.026% | -1.1% | 901 |
| DSW@2005-06-29 | DBI | 0.025% | 1.1% | 2075 |
| VECO@2004-01-02 | VECO | 0.025% | 1.1% | 2517 |
| VSTO@2015-02-10 | VSTO | -0.024% | -1.0% | 1452 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 1.0% | 2253 |
| TK@2004-01-02 | TK | -0.023% | -1.0% | 1742 |
| SMTC@2004-01-02 | SMTC | 0.023% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.023% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00068 | 295.4% | -0.2008% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1379% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1303% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1251% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1166% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1097% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00110 | 95.1% | -0.1042% | -0.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00092 | 108.3% | -0.0997% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00068 | 146.0% | 0.0990% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00087 | 112.2% | -0.0980% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.00 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **9,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
