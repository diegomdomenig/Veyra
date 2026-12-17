# r2_pm2_resid_mom_pca__sum

Unscaled PCA-residual sum over 12-1 months.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.15 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 17% / 39% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 4.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.05 |
| residual Sharpe after momentum and reversal | -0.15 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.06 |
| rank IC x 100 | 0.69 | 0.73 |
| IC t-stat | 4.34 | 3.71 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.15 |
| Sharpe, gross, best-net half-life | 0.28 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **-0.15** | 0.83 | 0.01 | 0.80 |
| unsmoothed (h0) | 0.28 | -0.18 | 0.90 | -0.01 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.24 | -0.03 | -0.03 | 0.08 | 0.89 | -0.02 | 0.41 | 0.08 | -0.26 | -0.36 | -0.27 | -0.21 | 0.30 | 0.84 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.28 | -0.18% | 1.16% | 9.2% |
| 2 | 0.08 | 0.28 | 0.37% | 0.60% | 4.7% |
| 5 | 0.11 | 0.28 | 0.50% | 0.46% | 3.7% |
| 10 | 0.12 | 0.27 | 0.54% | 0.40% | 3.2% |
| 20 | 0.12 | 0.27 | 0.53% | 0.36% | 2.9% |
| 40 | 0.13 | 0.27 | 0.54% | 0.34% | 2.7% |
| 60 | 0.14 | 0.28 | 0.60% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.68 | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 | 0.67 | 0.65 | 0.65 | 0.65 | 0.65 | 0.64 | 0.63 | 0.62 | 0.63 | 0.63 | 0.63 | 0.63 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 0.27 | 0.11 | 0.38 | -0.02 | 0.27 | 0.11 |
| 2013 | 0.42 | 0.46 | 0.26 | 0.73 | 0.25 | 0.46 | 0.26 |
| 2014 | 0.59 | 0.35 | 0.15 | 0.78 | 0.31 | 0.35 | 0.15 |
| 2015 | 1.65 | 1.03 | 0.90 | 1.03 | 0.73 | 1.03 | 0.90 |
| 2016 | -0.12 | -1.47 | -1.61 | -1.40 | -1.75 | -1.47 | -1.61 |
| 2017 | 1.01 | 0.89 | 0.73 | 0.95 | 0.59 | 0.89 | 0.73 |
| 2018 | 1.05 | 0.38 | 0.23 | 0.77 | 0.44 | 0.38 | 0.23 |
| 2019 | -0.02 | -0.10 | -0.23 | -0.40 | -0.71 | -0.10 | -0.23 |
| 2020 | 0.71 | 0.17 | 0.06 | -0.34 | -0.54 | 0.17 | 0.06 |
| 2021 | 1.08 | 1.06 | 0.93 | 1.04 | 0.72 | 1.06 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -105% of the gross P&L (17% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.16% against 1.19%).
- Against the market: long side 0.76% a year (Sharpe 0.25), short side 0.45% (Sharpe 0.19; positive = its names lagged the market); long share 63%. Raw: long 8.59%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.37% | -0.22 | 0.35 |
| mid | 88% | 1.05% | 0.51 | 0.35 |
| high | 43% | 0.51% | 0.28 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SDRL@2010-04-15 | SDRL | 0.071% | 5.9% | 1151 |
| TLRY@2018-07-19 | TLRY | -0.069% | -5.8% | 431 |
| AXSM@2015-11-19 | AXSM | 0.068% | 5.7% | 695 |
| AVII@2004-01-02 | SRPT | 0.063% | 5.3% | 2328 |
| OMI@2004-01-02 | OMI | 0.061% | 5.2% | 2367 |
| ENPH@2012-03-30 | ENPH | 0.060% | 5.0% | 989 |
| ARIA@2004-01-02 |  | 0.058% | 4.9% | 1257 |
| IMMU@2004-01-02 |  | 0.052% | 4.4% | 926 |
| AMD@2004-01-02 | AMD | 0.051% | 4.3% | 1532 |
| ARWR@2004-09-03 | ARWR | 0.050% | 4.2% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00303 | 140.1% | 0.4249% | 3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00185 | 199.7% | 0.3702% | 3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00253 | 145.0% | 0.3670% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00142 | 230.9% | -0.3277% | -2.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00267 | 101.1% | 0.2704% | 2.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00287 | 87.3% | 0.2507% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00245 | 97.6% | -0.2392% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00139 | 170.8% | -0.2369% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00262 | 87.7% | -0.2299% | -1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00312 | 70.5% | 0.2204% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -121% of the gross P&L (17% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.18% against 1.23%).
- Against the market: long side 0.85% a year (Sharpe 0.29), short side 0.40% (Sharpe 0.16; positive = its names lagged the market); long share 68%. Raw: long 8.68%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.40% | -0.24 | 0.35 |
| mid | 83% | 1.03% | 0.51 | 0.35 |
| high | 49% | 0.60% | 0.31 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.075% | 6.1% | 1257 |
| TLRY@2018-07-19 | TLRY | -0.068% | -5.5% | 431 |
| ENPH@2012-03-30 | ENPH | 0.057% | 4.7% | 989 |
| AXSM@2015-11-19 | AXSM | 0.057% | 4.7% | 695 |
| SDRL@2010-04-15 | SDRL | 0.057% | 4.6% | 1151 |
| OMI@2004-01-02 | OMI | 0.056% | 4.5% | 2367 |
| LL@2007-11-09 | LL | 0.055% | 4.5% | 2075 |
| TGTX@2013-05-30 | TGTX | 0.051% | 4.2% | 1558 |
| AEGR@2010-10-22 | AEGR | 0.050% | 4.1% | 817 |
| PLT@2004-01-02 | POLY | -0.049% | -4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 230.9% | -0.3546% | -2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00177 | 199.7% | 0.3532% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00247 | 140.1% | 0.3461% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00223 | 145.0% | 0.3239% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00247 | 130.0% | -0.3218% | -2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00176 | 168.1% | -0.2967% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00143 | 171.6% | -0.2449% | -2.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00127 | 188.8% | -0.2400% | -2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00234 | 97.6% | -0.2283% | -1.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00245 | 87.3% | 0.2137% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.72 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **3,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
