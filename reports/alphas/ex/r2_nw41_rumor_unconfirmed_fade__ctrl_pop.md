# r2_nw41_rumor_unconfirmed_fade__ctrl_pop

Control (any pop): -zr on every name with CAR(k-1, k) >= +2%, rumour or not, rows k+1 .. k+15, same exit, against every other name.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.42 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | -0.0071 / -3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.54 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.61 | 0.40 |
| residual Sharpe after momentum and reversal | 0.42 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.46 |
| rank IC x 100 | 0.12 | 0.15 |
| IC t-stat | 1.68 | 1.59 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.23 |
| Sharpe, gross, best-net half-life | 0.55 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | 0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.37 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.67 | **0.42** | -0.05 | 0.18 | 0.25 |
| unsmoothed (h0) | 0.61 | 0.05 | 0.00 | 0.34 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.18 | 0.20 | -0.15 | 0.03 | 0.37 | -0.24 | -0.28 | -0.04 | -0.35 | 0.15 | 0.15 | 0.03 | 0.05 | 0.01 | 0.37 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 0.61 | -2.66% | 3.48% | 27.6% |
| 2 | -0.80 | 0.61 | -1.34% | 2.11% | 16.7% |
| 5 | -0.58 | 0.64 | -0.89% | 1.63% | 12.9% |
| 10 | -0.38 | 0.67 | -0.56% | 1.28% | 10.2% |
| 20 | -0.30 | 0.55 | -0.44% | 0.98% | 7.8% |
| 40 | -0.35 | 0.31 | -0.53% | 0.75% | 5.9% |
| 60 | -0.38 | 0.19 | -0.60% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.09 | 0.09 | 0.10 | 0.06 | 0.03 | 0.03 | 0.01 | 0.01 | 0.05 | 0.03 | 0.04 | 0.02 | 0.00 | 0.06 | 0.05 | 0.05 | -0.00 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.91 | -0.48 | 1.11 | -2.50 | 0.70 | -0.31 |
| 2013 | 0.22 | -1.60 | -3.19 | 0.35 | -3.49 | -1.20 | -2.37 |
| 2014 | 0.26 | -0.16 | -1.53 | 0.22 | -2.85 | -0.20 | -1.21 |
| 2015 | -0.06 | -0.42 | -1.57 | -0.05 | -3.05 | -0.25 | -1.09 |
| 2016 | 0.45 | 1.76 | 0.47 | 0.74 | -2.63 | 1.59 | 0.55 |
| 2017 | 0.35 | -0.21 | -1.61 | 0.08 | -3.08 | -0.24 | -1.25 |
| 2018 | -0.02 | 0.30 | -0.97 | 0.88 | -2.46 | 0.11 | -0.81 |
| 2019 | 0.01 | 2.82 | 1.51 | 1.13 | -1.99 | 2.36 | 1.37 |
| 2020 | 0.18 | 1.34 | 0.70 | 1.26 | 0.04 | 1.41 | 0.78 |
| 2021 | -0.30 | 0.89 | 0.02 | 0.31 | -1.59 | 0.52 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.67

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.89% against 0.97%).
- Against the market: long side 1.04% a year (Sharpe 1.09), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 8.87%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.32 |
| mid | 63% | 0.62% | 0.78 | 0.33 |
| high | 37% | 0.36% | 0.45 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMA@2004-01-02 | CMA | -0.032% | -3.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.029% | 3.0% | 2328 |
| SGMO@2004-01-02 | SGMO | 0.027% | 2.7% | 1890 |
| QDEL@2004-01-02 | QDEL | -0.026% | -2.7% | 2517 |
| LE@2014-04-07 | LE | 0.026% | 2.6% | 1701 |
| CLR@2007-05-15 | CLR | -0.025% | -2.6% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.024% | 2.5% | 1595 |
| SGMS@2004-01-02 | SGMS | 0.024% | 2.4% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.023% | -2.4% | 2517 |
| CD@2004-01-02 | CAR | 0.023% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00163 | 146.0% | -0.2383% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1476% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1445% | 1.5% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00192 | -68.8% | 0.1321% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1257% | 1.3% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00470 | 26.0% | -0.1222% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00041 | 295.4% | 0.1206% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1194% | 1.2% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00182 | 62.4% | -0.1134% | -1.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00152 | -72.0% | 0.1095% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -19% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.05% against 1.07%).
- Against the market: long side 0.99% a year (Sharpe 1.07), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 8.84%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.23% | 0.30 | 0.32 |
| mid | 51% | 0.54% | 0.60 | 0.33 |
| high | 27% | 0.29% | 0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 0.040% | 3.8% | 2391 |
| GME@2004-01-02 | GME | -0.038% | -3.6% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.033% | 3.1% | 588 |
| MWK@2019-06-12 | ATER | -0.029% | -2.7% | 169 |
| UNT@2004-01-02 | UNT | 0.028% | 2.6% | 1929 |
| CCXI@2012-02-08 | CCXI | 0.028% | 2.6% | 483 |
| SGMO@2004-01-02 | SGMO | 0.027% | 2.5% | 1890 |
| AMC@2013-12-18 | AMC | -0.026% | -2.4% | 1491 |
| OMER@2009-10-08 | OMER | 0.026% | 2.4% | 1742 |
| PRTA@2012-12-21 | PRTA | 0.025% | 2.4% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00155 | 134.8% | -0.2095% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1763% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1617% | -1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00152 | 92.6% | -0.1407% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00159 | 85.3% | -0.1359% | -1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00143 | 92.7% | -0.1324% | -1.2% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00185 | -68.8% | 0.1271% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1220% | -1.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00239 | -49.7% | 0.1185% | 1.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00205 | -57.8% | 0.1182% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.03 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **79,837**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
