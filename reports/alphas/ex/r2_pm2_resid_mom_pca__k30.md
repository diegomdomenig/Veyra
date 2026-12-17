# r2_pm2_resid_mom_pca__k30

Main with 30 PCA factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.29 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -144% / 13% / 45% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | -0.02 |
| residual Sharpe after momentum and reversal | -0.29 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.03 |
| rank IC x 100 | 0.67 | 0.72 |
| IC t-stat | 4.15 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.74 | -0.07 |
| Sharpe, gross, best-net half-life | 0.25 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **-0.29** | 0.69 | 0.02 | 0.84 |
| unsmoothed (h0) | 0.23 | -0.39 | 0.74 | -0.00 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.11 | 0.21 | -0.02 | -0.02 | 0.03 | 0.89 | -0.04 | 0.43 | 0.11 | -0.29 | -0.36 | -0.29 | -0.20 | 0.33 | 0.84 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.23 | -0.64% | 1.20% | 9.5% |
| 2 | -0.01 | 0.23 | -0.04% | 0.58% | 4.6% |
| 5 | 0.03 | 0.23 | 0.11% | 0.44% | 3.5% |
| 10 | 0.04 | 0.22 | 0.16% | 0.37% | 2.9% |
| 20 | 0.05 | 0.22 | 0.18% | 0.32% | 2.6% |
| 40 | 0.07 | 0.23 | 0.22% | 0.30% | 2.4% |
| 60 | 0.09 | 0.25 | 0.31% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.65 | 0.65 | 0.64 | 0.64 | 0.64 | 0.64 | 0.64 | 0.62 | 0.62 | 0.63 | 0.63 | 0.62 | 0.61 | 0.60 | 0.60 | 0.61 | 0.61 | 0.60 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.23 | 0.04 | 0.18 | -0.33 | 0.23 | 0.04 |
| 2013 | 0.41 | 0.38 | 0.13 | 0.61 | -0.04 | 0.38 | 0.13 |
| 2014 | 0.59 | 0.15 | -0.09 | 0.49 | -0.11 | 0.15 | -0.09 |
| 2015 | 1.60 | 1.33 | 1.18 | 1.24 | 0.85 | 1.33 | 1.18 |
| 2016 | -0.27 | -1.73 | -1.90 | -1.60 | -2.05 | -1.73 | -1.90 |
| 2017 | 1.12 | 1.14 | 0.96 | 1.17 | 0.69 | 1.14 | 0.96 |
| 2018 | 1.01 | 0.35 | 0.19 | 0.77 | 0.35 | 0.35 | 0.19 |
| 2019 | -0.07 | -0.40 | -0.54 | -0.78 | -1.17 | -0.40 | -0.54 |
| 2020 | 0.71 | 0.11 | -0.01 | -0.36 | -0.61 | 0.11 | -0.01 |
| 2021 | 1.10 | 1.24 | 1.08 | 1.26 | 0.83 | 1.24 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -144% of the gross P&L (13% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.86% against 0.85%).
- Against the market: long side 0.52% a year (Sharpe 0.28), short side 0.33% (Sharpe 0.19; positive = its names lagged the market); long share 62%. Raw: long 8.36%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.13% | -0.12 | 0.32 |
| mid | 82% | 0.69% | 0.46 | 0.34 |
| high | 34% | 0.29% | 0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.052% | 6.2% | 989 |
| AXSM@2015-11-19 | AXSM | 0.046% | 5.4% | 695 |
| SDRL@2010-04-15 | SDRL | 0.041% | 4.8% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.037% | 4.3% | 1251 |
| ARIA@2004-01-02 |  | 0.036% | 4.2% | 1257 |
| NVDA@2004-01-02 | NVDA | 0.035% | 4.2% | 2517 |
| INHX@2004-06-04 |  | 0.034% | 4.1% | 40 |
| OMI@2004-01-02 | OMI | 0.034% | 4.0% | 2367 |
| IMMU@2004-01-02 |  | 0.034% | 4.0% | 926 |
| RNG@2013-09-27 | RNG | 0.033% | 3.9% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00235 | 140.1% | 0.3291% | 3.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00181 | 145.0% | 0.2621% | 3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00170 | 97.6% | -0.1663% | -2.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00188 | 87.3% | 0.1638% | 1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00224 | 70.5% | 0.1580% | 1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00153 | 101.1% | 0.1550% | 1.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00189 | -81.2% | -0.1532% | -1.8% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00173 | 87.7% | -0.1519% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1406% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1391% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -177% of the gross P&L (13% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.80% against 0.81%).
- Against the market: long side 0.60% a year (Sharpe 0.32), short side 0.22% (Sharpe 0.12; positive = its names lagged the market); long share 73%. Raw: long 8.44%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.11% | -0.10 | 0.32 |
| mid | 84% | 0.68% | 0.46 | 0.34 |
| high | 30% | 0.24% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.046% | 5.6% | 989 |
| ARIA@2004-01-02 |  | 0.044% | 5.4% | 1257 |
| AXSM@2015-11-19 | AXSM | 0.040% | 4.9% | 695 |
| NVDA@2004-01-02 | NVDA | 0.037% | 4.6% | 2517 |
| LL@2007-11-09 | LL | 0.035% | 4.3% | 2075 |
| SDRL@2010-04-15 | SDRL | 0.034% | 4.1% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.032% | 3.9% | 1251 |
| TUP@2004-01-02 | TUP | 0.031% | 3.8% | 2368 |
| RNG@2013-09-27 | RNG | 0.031% | 3.8% | 1616 |
| AEGR@2010-10-22 | AEGR | 0.030% | 3.7% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00183 | 140.1% | 0.2567% | 3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00149 | 145.0% | 0.2165% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2149% | -2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00164 | 130.0% | -0.2138% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1966% | -2.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00175 | 97.6% | -0.1708% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1529% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00165 | 83.0% | -0.1370% | -1.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1340% | -1.7% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00188 | 70.5% | 0.1328% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.73 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **3,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
