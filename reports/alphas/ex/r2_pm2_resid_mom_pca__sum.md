# r2_pm2_resid_mom_pca__sum

Unscaled PCA-residual sum over 12-1 months.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -107% / 17% / 29% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.05 |
| residual Sharpe after momentum and reversal | -0.14 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.06 |
| rank IC x 100 | 0.67 | 0.71 |
| IC t-stat | 4.25 | 3.64 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.15 |
| Sharpe, gross, best-net half-life | 0.29 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **-0.14** | 0.83 | 0.02 | 0.80 |
| unsmoothed (h0) | 0.29 | -0.15 | 0.90 | -0.01 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | 0.26 | -0.03 | -0.03 | 0.06 | 0.89 | -0.03 | 0.40 | 0.09 | -0.31 | -0.37 | -0.26 | -0.35 | 0.28 | 0.84 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.29 | -0.14% | 1.16% | 9.2% |
| 2 | 0.09 | 0.28 | 0.39% | 0.60% | 4.8% |
| 5 | 0.12 | 0.28 | 0.52% | 0.47% | 3.7% |
| 10 | 0.13 | 0.28 | 0.56% | 0.40% | 3.2% |
| 20 | 0.13 | 0.27 | 0.55% | 0.36% | 2.9% |
| 40 | 0.13 | 0.28 | 0.57% | 0.34% | 2.7% |
| 60 | 0.15 | 0.29 | 0.63% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.66 | 0.65 | 0.65 | 0.65 | 0.65 | 0.65 | 0.66 | 0.64 | 0.63 | 0.64 | 0.64 | 0.63 | 0.61 | 0.60 | 0.61 | 0.62 | 0.61 | 0.61 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.28 | 0.12 | 0.36 | -0.04 | 0.28 | 0.12 |
| 2013 | 0.47 | 0.40 | 0.20 | 0.68 | 0.20 | 0.40 | 0.20 |
| 2014 | 0.51 | 0.23 | 0.02 | 0.74 | 0.26 | 0.23 | 0.02 |
| 2015 | 1.64 | 1.05 | 0.93 | 1.11 | 0.81 | 1.05 | 0.93 |
| 2016 | -0.10 | -1.38 | -1.52 | -1.34 | -1.69 | -1.38 | -1.52 |
| 2017 | 0.99 | 0.98 | 0.83 | 0.95 | 0.58 | 0.98 | 0.83 |
| 2018 | 1.04 | 0.35 | 0.21 | 0.76 | 0.43 | 0.35 | 0.21 |
| 2019 | -0.06 | -0.12 | -0.25 | -0.40 | -0.71 | -0.12 | -0.25 |
| 2020 | 0.68 | 0.17 | 0.05 | -0.36 | -0.56 | 0.17 | 0.05 |
| 2021 | 1.03 | 1.13 | 1.00 | 1.13 | 0.81 | 1.13 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -107% of the gross P&L (17% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.15% against 1.22%).
- Against the market: long side 0.77% a year (Sharpe 0.26), short side 0.46% (Sharpe 0.20; positive = its names lagged the market); long share 63%. Raw: long 8.63%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.31% | -0.19 | 0.35 |
| mid | 84% | 1.02% | 0.50 | 0.35 |
| high | 41% | 0.51% | 0.28 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.070% | -5.7% | 431 |
| SDRL@2010-04-15 | SDRL | 0.070% | 5.7% | 1151 |
| AXSM@2015-11-19 | AXSM | 0.067% | 5.5% | 695 |
| AVII@2004-01-02 | SRPT | 0.062% | 5.0% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.061% | 5.0% | 989 |
| OMI@2004-01-02 | OMI | 0.059% | 4.9% | 2367 |
| ARIA@2004-01-02 |  | 0.058% | 4.7% | 1257 |
| AMC@2013-12-18 | AMC | -0.052% | -4.2% | 1398 |
| IMMU@2004-01-02 |  | 0.052% | 4.2% | 926 |
| AMD@2004-01-02 | AMD | 0.052% | 4.2% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00294 | 140.1% | 0.4117% | 3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00255 | 145.0% | 0.3694% | 3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00149 | 230.9% | -0.3438% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00165 | 199.7% | 0.3301% | 2.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00263 | 103.9% | 0.2734% | 2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00258 | 101.1% | 0.2604% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00286 | 87.3% | 0.2494% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00243 | 97.6% | -0.2370% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00266 | 87.7% | -0.2337% | -1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00307 | 70.5% | 0.2165% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -113% of the gross P&L (17% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.15% against 1.27%).
- Against the market: long side 0.87% a year (Sharpe 0.30), short side 0.43% (Sharpe 0.17; positive = its names lagged the market); long share 67%. Raw: long 8.72%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.32% | -0.19 | 0.35 |
| mid | 78% | 0.99% | 0.49 | 0.35 |
| high | 47% | 0.60% | 0.31 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.074% | 5.8% | 1257 |
| TLRY@2018-07-19 | TLRY | -0.069% | -5.5% | 431 |
| ENPH@2012-03-30 | ENPH | 0.058% | 4.5% | 989 |
| AXSM@2015-11-19 | AXSM | 0.057% | 4.5% | 695 |
| SDRL@2010-04-15 | SDRL | 0.056% | 4.4% | 1151 |
| OMI@2004-01-02 | OMI | 0.055% | 4.3% | 2367 |
| LL@2007-11-09 | LL | 0.054% | 4.2% | 2075 |
| TGTX@2013-05-30 | TGTX | 0.052% | 4.1% | 1579 |
| PLT@2004-01-02 | POLY | -0.049% | -3.8% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.049% | 3.8% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00160 | 230.9% | -0.3701% | -2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00248 | 140.1% | 0.3474% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00164 | 199.7% | 0.3278% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00223 | 145.0% | 0.3234% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00247 | 130.0% | -0.3218% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00177 | 168.1% | -0.2982% | -2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00240 | 103.9% | 0.2490% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00139 | 171.6% | -0.2381% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00230 | 97.6% | -0.2247% | -1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00244 | 87.3% | 0.2132% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.71 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **10,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
