# r2_pm1_resid_mom_beta__fit

Residual on market and loo industry, both loadings fitted.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.05 |
| residual Sharpe after momentum and reversal | 0.08 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.10 |
| rank IC x 100 | 0.78 | 0.91 |
| IC t-stat | 4.32 | 3.76 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.17 |
| Sharpe, gross, best-net half-life | 0.39 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.08** | 0.77 | 0.01 | 0.88 |
| unsmoothed (h0) | 0.35 | -0.07 | 0.84 | 0.00 | 0.94 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.19 | -0.00 | -0.03 | 0.01 | 0.91 | -0.01 | 0.46 | 0.12 | -0.30 | -0.38 | -0.29 | -0.20 | 0.33 | 0.87 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.35 | -0.09% | 1.22% | 9.7% |
| 2 | 0.13 | 0.35 | 0.52% | 0.59% | 4.7% |
| 5 | 0.17 | 0.35 | 0.66% | 0.44% | 3.5% |
| 10 | 0.18 | 0.35 | 0.71% | 0.37% | 2.9% |
| 20 | 0.19 | 0.34 | 0.73% | 0.33% | 2.6% |
| 40 | 0.21 | 0.36 | 0.80% | 0.30% | 2.4% |
| 60 | 0.24 | 0.39 | 0.90% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.76 | 0.74 | 0.74 | 0.75 | 0.74 | 0.72 | 0.71 | 0.71 | 0.72 | 0.72 | 0.73 | 0.71 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 0.33 | 0.14 | 0.22 | -0.27 | 0.33 | 0.14 |
| 2013 | 0.37 | 0.21 | -0.03 | 0.35 | -0.27 | 0.21 | -0.03 |
| 2014 | 0.61 | 0.31 | 0.08 | 0.53 | -0.04 | 0.31 | 0.08 |
| 2015 | 2.09 | 1.59 | 1.46 | 1.59 | 1.26 | 1.59 | 1.46 |
| 2016 | -0.13 | -1.15 | -1.29 | -1.13 | -1.55 | -1.15 | -1.29 |
| 2017 | 1.09 | 1.01 | 0.84 | 1.09 | 0.65 | 1.01 | 0.84 |
| 2018 | 1.01 | 0.34 | 0.18 | 0.67 | 0.28 | 0.34 | 0.18 |
| 2019 | 0.10 | -0.27 | -0.40 | -0.52 | -0.87 | -0.27 | -0.40 |
| 2020 | 1.01 | 0.53 | 0.41 | 0.02 | -0.22 | 0.53 | 0.41 |
| 2021 | 1.07 | 1.03 | 0.88 | 1.08 | 0.68 | 1.03 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -62% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.46% against 1.45%).
- Against the market: long side 0.80% a year (Sharpe 0.39), short side 0.65% (Sharpe 0.35; positive = its names lagged the market); long share 55%. Raw: long 8.64%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.19% | 0.16 | 0.32 |
| mid | 59% | 0.86% | 0.53 | 0.34 |
| high | 28% | 0.40% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.045% | 3.1% | 989 |
| AXSM@2015-11-19 | AXSM | 0.041% | 2.8% | 695 |
| SHOP@2015-05-21 | SHOP | 0.040% | 2.8% | 1340 |
| SDRL@2010-04-15 | SDRL | 0.036% | 2.5% | 1151 |
| AMC@2013-12-18 | AMC | -0.036% | -2.5% | 1487 |
| GNRC@2010-02-11 | GNRC | 0.035% | 2.4% | 2517 |
| GME@2004-01-02 | GME | -0.035% | -2.4% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.034% | 2.3% | 442 |
| INHX@2004-06-04 |  | 0.033% | 2.3% | 40 |
| AR@2013-10-10 | AR | 0.033% | 2.3% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00224 | 140.1% | 0.3139% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00156 | 145.0% | 0.2268% | 1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00222 | -81.2% | -0.1801% | -1.2% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00089 | 199.7% | 0.1782% | 1.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00191 | 87.3% | 0.1665% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00156 | 97.6% | -0.1524% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00088 | 170.8% | -0.1499% | -1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00141 | 101.1% | 0.1428% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00196 | 70.5% | 0.1384% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1311% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -90% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.38% against 1.38%).
- Against the market: long side 0.91% a year (Sharpe 0.44), short side 0.47% (Sharpe 0.24; positive = its names lagged the market); long share 66%. Raw: long 8.75%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.32 |
| mid | 68% | 0.94% | 0.58 | 0.34 |
| high | 31% | 0.43% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.039% | 2.8% | 1257 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.7% | 989 |
| LL@2007-11-09 | LL | 0.037% | 2.7% | 2075 |
| SHOP@2015-05-21 | SHOP | 0.035% | 2.5% | 1340 |
| AEGR@2010-10-22 | AEGR | 0.034% | 2.5% | 817 |
| AXSM@2015-11-19 | AXSM | 0.033% | 2.4% | 695 |
| CCw@2015-06-19 | CC | 0.033% | 2.4% | 1320 |
| SDRL@2010-04-15 | SDRL | 0.031% | 2.3% | 1151 |
| PENN@2004-01-02 | PENN | 0.031% | 2.2% | 2517 |
| GNRC@2010-02-11 | GNRC | 0.031% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00182 | 140.1% | 0.2549% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2361% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00136 | 145.0% | 0.1971% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00150 | 130.0% | -0.1950% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00080 | 199.7% | 0.1588% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00191 | -81.2% | -0.1553% | -1.1% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00155 | 95.1% | -0.1476% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00145 | 97.6% | -0.1418% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1400% | -1.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00185 | 69.6% | 0.1290% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.80 | 1.02 |

## Trials

Trials in this window, every evaluation counted: **1,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
