# r2_pm2_resid_mom_pca__k30

Main with 30 PCA factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.36 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 13% / 41% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 4.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 4.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | -0.05 |
| residual Sharpe after momentum and reversal | -0.36 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.01 |
| rank IC x 100 | 0.64 | 0.69 |
| IC t-stat | 4.01 | 3.51 |
| P&L t-stat, gross, unsmoothed | 0.68 | -0.15 |
| Sharpe, gross, best-net half-life | 0.22 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **-0.36** | 0.69 | 0.03 | 0.84 |
| unsmoothed (h0) | 0.21 | -0.46 | 0.74 | 0.00 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.23 | -0.01 | -0.03 | 0.01 | 0.88 | -0.06 | 0.42 | 0.12 | -0.35 | -0.37 | -0.27 | -0.33 | 0.31 | 0.84 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.21 | -0.71% | 1.20% | 9.5% |
| 2 | -0.03 | 0.20 | -0.11% | 0.59% | 4.6% |
| 5 | 0.01 | 0.20 | 0.03% | 0.44% | 3.5% |
| 10 | 0.02 | 0.20 | 0.08% | 0.37% | 2.9% |
| 20 | 0.03 | 0.19 | 0.09% | 0.32% | 2.6% |
| 40 | 0.04 | 0.20 | 0.13% | 0.30% | 2.4% |
| 60 | 0.06 | 0.22 | 0.22% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.62 | 0.62 | 0.61 | 0.61 | 0.61 | 0.61 | 0.61 | 0.59 | 0.59 | 0.60 | 0.60 | 0.59 | 0.58 | 0.56 | 0.57 | 0.58 | 0.58 | 0.57 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.14 | -0.06 | 0.13 | -0.38 | 0.14 | -0.06 |
| 2013 | 0.42 | 0.19 | -0.06 | 0.43 | -0.21 | 0.19 | -0.06 |
| 2014 | 0.52 | 0.03 | -0.21 | 0.46 | -0.16 | 0.03 | -0.21 |
| 2015 | 1.58 | 1.35 | 1.20 | 1.29 | 0.90 | 1.35 | 1.20 |
| 2016 | -0.25 | -1.69 | -1.85 | -1.56 | -2.00 | -1.69 | -1.85 |
| 2017 | 1.08 | 1.21 | 1.03 | 1.13 | 0.65 | 1.21 | 1.03 |
| 2018 | 0.99 | 0.32 | 0.15 | 0.76 | 0.34 | 0.32 | 0.15 |
| 2019 | -0.11 | -0.42 | -0.57 | -0.81 | -1.20 | -0.42 | -0.57 |
| 2020 | 0.66 | 0.06 | -0.06 | -0.39 | -0.64 | 0.06 | -0.06 |
| 2021 | 1.05 | 1.27 | 1.11 | 1.31 | 0.88 | 1.27 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -158% of the gross P&L (13% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.75% against 0.76%).
- Against the market: long side 0.51% a year (Sharpe 0.28), short side 0.25% (Sharpe 0.15; positive = its names lagged the market); long share 67%. Raw: long 8.38%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.11% | -0.10 | 0.32 |
| mid | 83% | 0.63% | 0.42 | 0.34 |
| high | 32% | 0.24% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.052% | 6.8% | 989 |
| AXSM@2015-11-19 | AXSM | 0.047% | 6.2% | 695 |
| SDRL@2010-04-15 | SDRL | 0.040% | 5.3% | 1151 |
| ARIA@2004-01-02 |  | 0.036% | 4.7% | 1257 |
| SHOP@2015-05-21 | SHOP | 0.036% | 4.7% | 1251 |
| PCYC@2004-01-02 |  | 0.036% | 4.7% | 857 |
| NVDA@2004-01-02 | NVDA | 0.035% | 4.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.034% | -4.5% | 1398 |
| INHX@2004-06-04 |  | 0.033% | 4.4% | 40 |
| OMI@2004-01-02 | OMI | 0.033% | 4.3% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00228 | 140.1% | 0.3190% | 4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00182 | 145.0% | 0.2635% | 3.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00170 | 97.6% | -0.1659% | -2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00186 | 87.3% | 0.1627% | 2.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00227 | 70.5% | 0.1599% | 2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00193 | -81.2% | -0.1569% | -2.1% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00176 | 87.7% | -0.1546% | -2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00152 | 101.1% | 0.1536% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1448% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1319% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -203% of the gross P&L (13% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.70% against 0.74%).
- Against the market: long side 0.60% a year (Sharpe 0.32), short side 0.15% (Sharpe 0.08; positive = its names lagged the market); long share 80%. Raw: long 8.46%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.11% | -0.10 | 0.32 |
| mid | 83% | 0.61% | 0.41 | 0.34 |
| high | 32% | 0.23% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.046% | 6.2% | 989 |
| ARIA@2004-01-02 |  | 0.044% | 6.0% | 1257 |
| AXSM@2015-11-19 | AXSM | 0.040% | 5.5% | 695 |
| NVDA@2004-01-02 | NVDA | 0.037% | 4.9% | 2517 |
| LL@2007-11-09 | LL | 0.035% | 4.7% | 2075 |
| SDRL@2010-04-15 | SDRL | 0.033% | 4.5% | 1151 |
| PCYC@2004-01-02 |  | 0.033% | 4.4% | 857 |
| PLT@2004-01-02 | POLY | -0.032% | -4.3% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.031% | 4.2% | 1251 |
| TUP@2004-01-02 | TUP | 0.031% | 4.2% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00180 | 140.1% | 0.2522% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2270% | -3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00150 | 145.0% | 0.2167% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00166 | 130.0% | -0.2155% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1882% | -2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00177 | 97.6% | -0.1730% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00097 | 146.0% | -0.1422% | -1.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00166 | -81.2% | -0.1350% | -1.8% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00190 | 70.5% | 0.1341% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00161 | 83.0% | -0.1333% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.70 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **9,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
