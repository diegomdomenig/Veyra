# r2_pm6_id_mom_term__bench_tot

Benchmark: T-stat of the industry-relative total return, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.07 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.07 |
| residual Sharpe after momentum and reversal | -0.07 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.09 |
| rank IC x 100 | 0.88 | 0.92 |
| IC t-stat | 4.48 | 3.53 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.23 |
| Sharpe, gross, best-net half-life | 0.35 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **-0.07** | 0.92 | 0.02 | 0.90 |
| unsmoothed (h0) | 0.33 | -0.30 | 1.02 | -0.00 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.18 | 0.02 | -0.04 | 0.00 | 0.91 | -0.03 | 0.46 | 0.12 | -0.38 | -0.40 | -0.28 | -0.31 | 0.32 | 0.89 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.33 | 0.06% | 1.24% | 9.9% |
| 2 | 0.15 | 0.33 | 0.69% | 0.61% | 4.8% |
| 5 | 0.19 | 0.34 | 0.85% | 0.45% | 3.6% |
| 10 | 0.19 | 0.33 | 0.89% | 0.38% | 3.0% |
| 20 | 0.19 | 0.32 | 0.87% | 0.33% | 2.7% |
| 40 | 0.20 | 0.33 | 0.88% | 0.31% | 2.5% |
| 60 | 0.22 | 0.35 | 0.98% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.87 | 0.85 | 0.85 | 0.85 | 0.84 | 0.82 | 0.81 | 0.80 | 0.81 | 0.82 | 0.81 | 0.80 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 0.60 | 0.42 | 0.46 | 0.00 | 0.60 | 0.42 |
| 2013 | 0.71 | 0.81 | 0.61 | 0.72 | 0.19 | 0.81 | 0.61 |
| 2014 | 0.60 | 0.13 | -0.08 | 0.58 | 0.04 | 0.13 | -0.08 |
| 2015 | 2.32 | 1.54 | 1.44 | 1.54 | 1.28 | 1.54 | 1.44 |
| 2016 | -0.08 | -1.44 | -1.57 | -1.20 | -1.60 | -1.44 | -1.57 |
| 2017 | 1.06 | 0.85 | 0.69 | 0.84 | 0.43 | 0.85 | 0.69 |
| 2018 | 1.08 | 0.41 | 0.26 | 0.79 | 0.43 | 0.41 | 0.26 |
| 2019 | 0.14 | -0.38 | -0.50 | -0.55 | -0.87 | -0.38 | -0.50 |
| 2020 | 0.98 | 0.48 | 0.39 | -0.07 | -0.26 | 0.48 | 0.39 |
| 2021 | 1.25 | 0.69 | 0.58 | 0.82 | 0.48 | 0.69 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -79% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.56% against 1.53%).
- Against the market: long side 0.96% a year (Sharpe 0.39), short side 0.58% (Sharpe 0.27; positive = its names lagged the market); long share 62%. Raw: long 8.82%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.10% | 0.08 | 0.32 |
| mid | 64% | 0.98% | 0.52 | 0.34 |
| high | 29% | 0.45% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.046% | 3.0% | 989 |
| GME@2004-01-02 | GME | -0.045% | -3.0% | 2285 |
| AXSM@2015-11-19 | AXSM | 0.043% | 2.8% | 695 |
| AMC@2013-12-18 | AMC | -0.039% | -2.5% | 1491 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.5% | 1407 |
| PCYC@2004-01-02 |  | 0.038% | 2.5% | 857 |
| FLGT@2016-09-29 | FLGT | 0.037% | 2.4% | 442 |
| NVDA@2004-01-02 | NVDA | 0.037% | 2.4% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.036% | 2.4% | 1151 |
| EHTH@2006-10-13 | EHTH | 0.036% | 2.3% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00228 | 140.1% | 0.3192% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00154 | 145.0% | 0.2229% | 1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00221 | -81.2% | -0.1795% | -1.2% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00085 | 199.7% | 0.1700% | 1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00192 | 87.3% | 0.1680% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00210 | 70.5% | 0.1480% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1409% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00159 | 87.7% | -0.1392% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1387% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00136 | 101.1% | 0.1377% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -100% of the gross P&L (13% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.52% against 1.55%).
- Against the market: long side 1.07% a year (Sharpe 0.43), short side 0.48% (Sharpe 0.21; positive = its names lagged the market); long share 69%. Raw: long 8.93%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.32 |
| mid | 67% | 1.04% | 0.54 | 0.34 |
| high | 34% | 0.53% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.041% | 2.6% | 2075 |
| ENPH@2012-03-30 | ENPH | 0.040% | 2.6% | 989 |
| PCYC@2004-01-02 |  | 0.037% | 2.4% | 857 |
| NVDA@2004-01-02 | NVDA | 0.037% | 2.4% | 2517 |
| ARIA@2004-01-02 |  | 0.036% | 2.4% | 1257 |
| SCST@2004-01-02 | SAIA | 0.035% | 2.3% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.033% | 2.2% | 1407 |
| AXSM@2015-11-19 | AXSM | 0.033% | 2.1% | 695 |
| FLGT@2016-09-29 | FLGT | 0.033% | 2.1% | 442 |
| AEGR@2010-10-22 | AEGR | 0.032% | 2.0% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00186 | 140.1% | 0.2602% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00152 | 130.0% | -0.1979% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00131 | 145.0% | 0.1899% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1825% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1772% | -1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00193 | -81.2% | -0.1566% | -1.0% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1555% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1389% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00140 | 97.6% | -0.1369% | -0.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00179 | 69.6% | 0.1244% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.93 | 1.16 |

## Trials

Trials in this window, every evaluation counted: **5,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
