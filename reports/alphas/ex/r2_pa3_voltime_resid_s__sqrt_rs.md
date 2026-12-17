# r2_pa3_voltime_resid_s__sqrt_rs

The plain PCA residual, then each day x (Vbar / dv)^0.5 before the OU fit (residual measured in trading time, not the return).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.58 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.96 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.47% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.93 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.78 | 0.82 |
| residual Sharpe after momentum and reversal | 0.58 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.03 |
| rank IC x 100 | -0.01 | 0.16 |
| IC t-stat | -0.09 | 1.86 |
| P&L t-stat, gross, unsmoothed | 1.99 | 2.23 |
| Sharpe, gross, best-net half-life | 0.66 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.91 | **0.58** | 0.06 | 0.17 | 0.23 |
| unsmoothed (h0) | 0.78 | 0.40 | 0.06 | 0.22 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.20 | 0.23 | -0.09 | 0.04 | 0.19 | 0.34 | -0.29 | 0.08 | -0.11 | -0.07 | -0.05 | -0.12 | -0.07 | 0.06 | 0.26 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 0.78 | -3.48% | 4.49% | 35.6% |
| 2 | -0.59 | 0.90 | -0.89% | 1.99% | 15.8% |
| 5 | -0.20 | 0.91 | -0.29% | 1.37% | 10.9% |
| 10 | -0.08 | 0.84 | -0.11% | 1.08% | 8.6% |
| 20 | 0.05 | 0.81 | 0.08% | 0.88% | 7.0% |
| 40 | 0.10 | 0.72 | 0.15% | 0.73% | 5.8% |
| 60 | 0.11 | 0.66 | 0.19% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.03 | 0.05 | 0.06 | 0.08 | 0.07 | 0.06 | 0.05 | 0.04 | 0.05 | 0.08 | 0.04 | 0.05 | 0.02 | 0.03 | 0.03 | 0.02 | -0.05 | -0.06 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.68 | -0.85 | 0.22 | -4.49 | 1.26 | 0.62 |
| 2013 | 0.22 | 1.16 | -0.54 | 1.74 | -3.29 | 0.24 | -0.44 |
| 2014 | 0.23 | 0.45 | -0.89 | 1.14 | -2.82 | -1.11 | -1.65 |
| 2015 | 0.21 | 0.82 | -0.67 | 1.50 | -3.00 | -0.41 | -0.99 |
| 2016 | -0.26 | 0.01 | -1.23 | -0.50 | -4.06 | 0.15 | -0.51 |
| 2017 | 0.32 | 2.04 | 0.59 | 1.84 | -2.84 | 2.30 | 1.73 |
| 2018 | 0.10 | 1.00 | -0.26 | 2.00 | -1.56 | -0.29 | -0.91 |
| 2019 | -0.43 | 0.11 | -1.39 | -0.75 | -4.91 | 0.76 | 0.09 |
| 2020 | -0.17 | 0.93 | 0.33 | 0.50 | -0.88 | 1.32 | 0.93 |
| 2021 | -0.01 | 2.24 | 1.25 | 1.79 | -1.02 | 1.82 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.91

- Top 1% of name-days: 87% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.34% against 1.32%).
- Against the market: long side 0.54% a year (Sharpe 0.67), short side 0.79% (Sharpe 1.03; positive = its names lagged the market); long share 40%. Raw: long 8.38%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.63% | 0.76 | 0.34 |
| mid | 28% | 0.37% | 0.48 | 0.33 |
| high | 25% | 0.32% | 0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMTC@2004-01-02 | SMTC | 0.032% | 2.5% | 2439 |
| INSM@2004-01-02 | INSM | 0.032% | 2.4% | 2053 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 2.3% | 2315 |
| ICPT@2004-01-02 | ICPT | -0.029% | -2.2% | 1962 |
| KRA@2009-12-17 | KRA | -0.029% | -2.2% | 2468 |
| BTE@2006-03-27 | BTE | -0.026% | -2.0% | 980 |
| SEDG@2015-03-26 | SEDG | 0.025% | 1.9% | 1448 |
| TGI@2004-01-02 | TGI | 0.024% | 1.8% | 2517 |
| SPLK@2012-04-19 | SPLK | 0.024% | 1.8% | 2166 |
| UCO@2004-01-02 | AROC | 0.023% | 1.8% | 1978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00102 | 281.1% | -0.2859% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1959% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00075 | 199.7% | 0.1504% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00106 | 140.1% | 0.1486% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00082 | 171.6% | 0.1413% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1215% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1191% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1164% | 0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00057 | 188.8% | 0.1078% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00115 | 92.6% | -0.1063% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 80% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.29% against 1.26%).
- Against the market: long side 0.58% a year (Sharpe 0.64), short side 0.68% (Sharpe 0.83; positive = its names lagged the market); long share 46%. Raw: long 8.43%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.56% | 0.67 | 0.34 |
| mid | 17% | 0.22% | 0.27 | 0.33 |
| high | 38% | 0.48% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 3.1% | 1989 |
| SNTA@2007-02-06 | MDGL | 0.028% | 2.2% | 1152 |
| BTE@2006-03-27 | BTE | -0.027% | -2.2% | 934 |
| SMTC@2004-01-02 | SMTC | 0.027% | 2.2% | 2294 |
| KRA@2009-12-17 | KRA | -0.026% | -2.0% | 2315 |
| HA@2004-01-02 | HA | -0.025% | -2.0% | 2265 |
| SPWRA@2008-09-30 | SPWR | 0.025% | 2.0% | 2208 |
| ICPT@2004-01-02 | ICPT | -0.024% | -1.9% | 1825 |
| CLVS@2011-11-16 | CLVS | 0.024% | 1.9% | 1724 |
| HP@2004-01-02 | HP | 0.023% | 1.8% | 2460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00087 | 281.1% | -0.2456% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00112 | 145.0% | 0.1620% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1608% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1507% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00098 | 140.1% | 0.1367% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1200% | 1.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00153 | 76.6% | 0.1170% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1149% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00057 | 199.7% | 0.1144% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00086 | 130.0% | -0.1122% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **3,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
