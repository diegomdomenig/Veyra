# r2_pm2_resid_mom_pca

T-stat of the OOS 15-factor PCA residual over t-252..t-22, z (catalogue main).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -119% / 13% / 31% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | -0.02 |
| residual Sharpe after momentum and reversal | -0.19 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.05 |
| rank IC x 100 | 0.70 | 0.76 |
| IC t-stat | 4.27 | 3.72 |
| P&L t-stat, gross, unsmoothed | 0.80 | -0.07 |
| Sharpe, gross, best-net half-life | 0.29 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **-0.19** | 0.70 | 0.02 | 0.84 |
| unsmoothed (h0) | 0.25 | -0.33 | 0.75 | -0.00 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.11 | 0.21 | -0.02 | -0.02 | 0.03 | 0.89 | -0.04 | 0.42 | 0.12 | -0.29 | -0.37 | -0.28 | -0.20 | 0.33 | 0.84 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.25 | -0.56% | 1.20% | 9.5% |
| 2 | 0.01 | 0.25 | 0.05% | 0.58% | 4.6% |
| 5 | 0.06 | 0.25 | 0.20% | 0.44% | 3.5% |
| 10 | 0.07 | 0.24 | 0.25% | 0.37% | 2.9% |
| 20 | 0.08 | 0.24 | 0.28% | 0.32% | 2.6% |
| 40 | 0.10 | 0.26 | 0.35% | 0.30% | 2.4% |
| 60 | 0.13 | 0.29 | 0.45% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.69 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.66 | 0.65 | 0.66 | 0.66 | 0.65 | 0.64 | 0.63 | 0.64 | 0.64 | 0.64 | 0.64 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.22 | 0.03 | 0.15 | -0.35 | 0.22 | 0.03 |
| 2013 | 0.43 | 0.38 | 0.13 | 0.67 | 0.04 | 0.38 | 0.13 |
| 2014 | 0.61 | 0.15 | -0.08 | 0.47 | -0.13 | 0.15 | -0.08 |
| 2015 | 1.71 | 1.44 | 1.29 | 1.33 | 0.95 | 1.44 | 1.29 |
| 2016 | -0.23 | -1.65 | -1.81 | -1.57 | -2.01 | -1.65 | -1.81 |
| 2017 | 1.14 | 1.18 | 1.00 | 1.20 | 0.74 | 1.18 | 1.00 |
| 2018 | 1.06 | 0.40 | 0.24 | 0.81 | 0.41 | 0.40 | 0.24 |
| 2019 | -0.05 | -0.42 | -0.57 | -0.77 | -1.15 | -0.42 | -0.57 |
| 2020 | 0.76 | 0.10 | -0.02 | -0.39 | -0.63 | 0.10 | -0.02 |
| 2021 | 1.10 | 1.35 | 1.20 | 1.26 | 0.84 | 1.35 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -119% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.01% against 0.99%).
- Against the market: long side 0.59% a year (Sharpe 0.31), short side 0.41% (Sharpe 0.24; positive = its names lagged the market); long share 59%. Raw: long 8.43%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.09% | -0.08 | 0.32 |
| mid | 78% | 0.77% | 0.50 | 0.34 |
| high | 31% | 0.31% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.047% | 4.7% | 695 |
| SDRL@2010-04-15 | SDRL | 0.040% | 4.0% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.039% | 3.9% | 1251 |
| ENPH@2012-03-30 | ENPH | 0.038% | 3.9% | 989 |
| ARIA@2004-01-02 |  | 0.037% | 3.8% | 1257 |
| NVDA@2004-01-02 | NVDA | 0.036% | 3.6% | 2517 |
| INHX@2004-06-04 |  | 0.035% | 3.5% | 40 |
| OMI@2004-01-02 | OMI | 0.034% | 3.4% | 2367 |
| BLDP@2004-01-02 | BLDP | 0.033% | 3.4% | 525 |
| AMC@2013-12-18 | AMC | -0.032% | -3.3% | 1398 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00238 | 140.1% | 0.3333% | 3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00180 | 145.0% | 0.2610% | 2.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00195 | 87.3% | 0.1702% | 1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00171 | 97.6% | -0.1668% | -1.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00231 | 70.5% | 0.1631% | 1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00154 | 101.1% | 0.1559% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1558% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00192 | -81.2% | -0.1557% | -1.6% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00173 | 87.7% | -0.1516% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1399% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -178% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.89% against 0.89%).
- Against the market: long side 0.65% a year (Sharpe 0.34), short side 0.25% (Sharpe 0.14; positive = its names lagged the market); long share 72%. Raw: long 8.49%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.12% | -0.10 | 0.32 |
| mid | 83% | 0.74% | 0.50 | 0.34 |
| high | 29% | 0.26% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.045% | 5.0% | 1257 |
| AXSM@2015-11-19 | AXSM | 0.040% | 4.5% | 695 |
| NVDA@2004-01-02 | NVDA | 0.038% | 4.2% | 2517 |
| PLT@2004-01-02 | POLY | -0.037% | -4.1% | 2517 |
| LL@2007-11-09 | LL | 0.036% | 4.0% | 2075 |
| SHOP@2015-05-21 | SHOP | 0.034% | 3.8% | 1251 |
| SDRL@2010-04-15 | SDRL | 0.034% | 3.8% | 1151 |
| ENPH@2012-03-30 | ENPH | 0.031% | 3.5% | 989 |
| BLDP@2004-01-02 | BLDP | 0.030% | 3.3% | 525 |
| TUP@2004-01-02 | TUP | 0.029% | 3.3% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00188 | 140.1% | 0.2639% | 3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2263% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00169 | 130.0% | -0.2202% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00148 | 145.0% | 0.2149% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1936% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00171 | 97.6% | -0.1671% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1461% | -1.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00196 | 70.5% | 0.1385% | 1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1341% | -1.5% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00161 | 83.0% | -0.1336% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.76 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **2,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
