# r2_pm1_resid_mom_beta__bench_raw

Benchmark: T-stat of the raw log return, 12-1.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.07 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.37 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 14% / 23% |
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 4.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.79% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.18 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.17 |
| residual Sharpe after momentum and reversal | -0.07 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.20 |
| rank IC x 100 | 0.92 | 1.16 |
| IC t-stat | 4.53 | 4.30 |
| P&L t-stat, gross, unsmoothed | 1.20 | 0.55 |
| Sharpe, gross, best-net half-life | 0.36 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **-0.07** | 1.03 | -0.00 | 0.98 |
| unsmoothed (h0) | 0.36 | -0.13 | 1.04 | 0.00 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.17 | 0.01 | -0.04 | 0.02 | 0.92 | -0.02 | 0.48 | 0.12 | -0.30 | -0.38 | -0.30 | -0.19 | 0.34 | 0.90 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.36 | 0.22% | 1.24% | 9.9% |
| 2 | 0.18 | 0.36 | 0.86% | 0.61% | 4.8% |
| 5 | 0.21 | 0.36 | 0.99% | 0.46% | 3.6% |
| 10 | 0.21 | 0.35 | 0.99% | 0.38% | 3.0% |
| 20 | 0.21 | 0.34 | 0.96% | 0.34% | 2.7% |
| 40 | 0.22 | 0.34 | 0.99% | 0.31% | 2.5% |
| 60 | 0.24 | 0.36 | 1.07% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.91 | 0.91 | 0.91 | 0.91 | 0.91 | 0.91 | 0.91 | 0.89 | 0.88 | 0.89 | 0.88 | 0.86 | 0.85 | 0.85 | 0.85 | 0.85 | 0.85 | 0.84 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 0.41 | 0.16 | 0.39 | -0.05 | 0.44 | 0.27 |
| 2013 | 0.76 | 0.81 | 0.51 | 0.86 | 0.33 | 0.77 | 0.57 |
| 2014 | 0.69 | 0.49 | 0.19 | 0.60 | 0.07 | 0.16 | -0.04 |
| 2015 | 2.32 | 1.56 | 1.40 | 1.52 | 1.25 | 1.56 | 1.45 |
| 2016 | -0.21 | -1.29 | -1.51 | -1.25 | -1.64 | -1.39 | -1.52 |
| 2017 | 1.10 | 0.91 | 0.68 | 1.01 | 0.61 | 1.04 | 0.88 |
| 2018 | 1.10 | 0.69 | 0.48 | 0.77 | 0.41 | 0.39 | 0.25 |
| 2019 | 0.19 | -0.50 | -0.68 | -0.50 | -0.81 | -0.30 | -0.41 |
| 2020 | 1.18 | 0.17 | 0.06 | 0.07 | -0.11 | 0.48 | 0.39 |
| 2021 | 1.41 | 0.83 | 0.66 | 0.79 | 0.48 | 0.71 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: -73% of the gross P&L (14% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.72% against 1.72%).
- Against the market: long side 1.10% a year (Sharpe 0.40), short side 0.62% (Sharpe 0.28; positive = its names lagged the market); long share 64%. Raw: long 8.94%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.33 |
| mid | 63% | 1.08% | 0.57 | 0.34 |
| high | 36% | 0.62% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.046% | 2.7% | 695 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.5% | 989 |
| SHOP@2015-05-21 | SHOP | 0.040% | 2.3% | 1407 |
| ARIA@2004-01-02 |  | 0.039% | 2.3% | 1257 |
| PRPL@2018-02-05 | PRPL | 0.039% | 2.3% | 442 |
| TGTX@2013-05-30 | TGTX | 0.038% | 2.2% | 1558 |
| CCw@2015-06-19 | CC | 0.037% | 2.2% | 1385 |
| INHX@2004-06-04 |  | 0.037% | 2.1% | 40 |
| SDRL@2010-04-15 | SDRL | 0.036% | 2.1% | 1151 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.1% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00250 | 140.1% | 0.3505% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00182 | 130.0% | -0.2369% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00150 | 145.0% | 0.2167% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2120% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00188 | 97.6% | -0.1840% | -1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00195 | -81.2% | -0.1579% | -0.9% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00177 | 87.3% | 0.1543% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00074 | 199.7% | 0.1484% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00150 | 98.0% | 0.1465% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1453% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -77% of the gross P&L (14% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.71% against 1.71%).
- Against the market: long side 1.10% a year (Sharpe 0.40), short side 0.61% (Sharpe 0.28; positive = its names lagged the market); long share 64%. Raw: long 8.94%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.33 |
| mid | 66% | 1.12% | 0.59 | 0.34 |
| high | 36% | 0.61% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.046% | 2.7% | 695 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.5% | 989 |
| SHOP@2015-05-21 | SHOP | 0.040% | 2.3% | 1407 |
| PRPL@2018-02-05 | PRPL | 0.039% | 2.3% | 442 |
| CCw@2015-06-19 | CC | 0.039% | 2.3% | 1385 |
| ARIA@2004-01-02 |  | 0.038% | 2.2% | 1257 |
| INHX@2004-06-04 |  | 0.036% | 2.1% | 40 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.1% | 817 |
| TROX@2012-06-18 | TROX | 0.035% | 2.1% | 1658 |
| LL@2007-11-09 | LL | 0.035% | 2.0% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00245 | 140.1% | 0.3430% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00189 | 130.0% | -0.2455% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2228% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00153 | 145.0% | 0.2224% | 1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00186 | 97.6% | -0.1811% | -1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00191 | -81.2% | -0.1554% | -0.9% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00076 | 199.7% | 0.1511% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00172 | 87.3% | 0.1502% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1436% | -0.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00202 | 69.6% | 0.1409% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.92 | 1.22 |

## Trials

Trials in this window, every evaluation counted: **1,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
