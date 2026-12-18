# r2_pr3_ivol_term_structure__rise_xrev

The rise score after removing the 5- and 21-session returns among the rising names.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.09 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.01 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 12% / 133% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.25 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.25 |
| residual Sharpe after momentum and reversal | -0.09 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.21 |
| rank IC x 100 | 0.23 | 0.24 |
| IC t-stat | 2.56 | 2.57 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.73 |
| Sharpe, gross, best-net half-life | -0.00 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.09 | **-0.09** | 0.14 | 0.02 | 0.14 |
| unsmoothed (h0) | 0.09 | -0.04 | 0.10 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.42 | -0.08 | -0.04 | 0.39 | 0.47 | -0.04 | 0.27 | -0.13 | -0.34 | -0.35 | -0.35 | -0.34 | 0.34 | 0.54 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.79 | 0.09 | -5.09% | 5.00% | 39.7% |
| 2 | -1.44 | -0.02 | -2.50% | 2.22% | 17.6% |
| 5 | -0.94 | 0.09 | -1.61% | 1.51% | 12.0% |
| 10 | -0.76 | -0.00 | -1.35% | 1.09% | 8.6% |
| 20 | -0.42 | 0.04 | -0.81% | 0.63% | 5.0% |
| 40 | -0.33 | 0.01 | -0.66% | 0.44% | 3.5% |
| 60 | -0.33 | -0.00 | -0.67% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.19 | 0.16 | 0.16 | 0.15 | 0.10 | 0.07 | 0.10 | 0.05 | 0.05 | 0.04 | 0.00 | 0.05 | 0.06 | 0.04 | 0.06 | 0.03 | 0.06 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.34 | -1.88 | -0.47 | -4.64 | -0.55 | -1.08 |
| 2013 | 0.07 | -0.60 | -2.10 | -1.43 | -5.34 | -0.54 | -1.01 |
| 2014 | 0.23 | 0.66 | -0.71 | 0.04 | -3.62 | -0.23 | -0.72 |
| 2015 | 0.28 | 0.29 | -0.84 | 0.34 | -2.87 | 0.97 | 0.66 |
| 2016 | 0.29 | -1.03 | -2.21 | -0.69 | -4.12 | -1.56 | -1.86 |
| 2017 | 0.14 | -0.72 | -1.97 | -0.28 | -3.87 | 0.11 | -0.32 |
| 2018 | 0.32 | 0.77 | -0.49 | 0.15 | -3.82 | 0.99 | 0.63 |
| 2019 | 0.01 | -0.87 | -2.16 | -0.53 | -3.73 | -1.13 | -1.56 |
| 2020 | 0.90 | 1.90 | 1.30 | 1.89 | 0.13 | 1.30 | 1.09 |
| 2021 | -0.14 | -0.84 | -1.63 | -0.23 | -2.39 | -0.77 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.09

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.15%).
- Against the market: long side 0.24% a year (Sharpe 0.18), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 127%. Raw: long 8.08%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -120% | -0.18% | -0.17 | 0.33 |
| mid | 89% | 0.13% | 0.14 | 0.33 |
| high | 131% | 0.19% | 0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.067% | 45.2% | 809 |
| MGNX@2013-10-10 | MGNX | -0.059% | -40.0% | 953 |
| ENPH@2012-03-30 | ENPH | 0.055% | 37.0% | 628 |
| STRP@2013-08-01 |  | 0.054% | 36.2% | 229 |
| ALNY@2004-05-28 | ALNY | 0.039% | 26.0% | 2047 |
| GEB@2004-01-02 | INO | 0.038% | 25.7% | 820 |
| TSLA@2010-06-29 | TSLA | 0.037% | 24.9% | 1940 |
| OMI@2004-01-02 | OMI | 0.036% | 24.3% | 1811 |
| QDEL@2004-01-02 | QDEL | -0.035% | -23.9% | 1986 |
| RRGB@2004-01-02 | RRGB | -0.033% | -22.4% | 1893 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00155 | 230.9% | -0.3579% | -24.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00201 | 151.2% | 0.3042% | 20.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00175 | 145.0% | 0.2536% | 17.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00139 | 172.2% | -0.2391% | -16.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00196 | 121.7% | -0.2387% | -16.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00194 | 112.4% | 0.2184% | 14.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00189 | 98.0% | 0.1855% | 12.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00174 | 95.2% | 0.1653% | 11.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00145 | 108.0% | -0.1563% | -10.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00180 | -86.4% | 0.1551% | 10.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -216% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against 0.16%).
- Against the market: long side -0.16% a year (Sharpe -0.08), short side 0.33% (Sharpe 0.18; positive = its names lagged the market); long share -91%. Raw: long 7.71%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -82% | -0.13% | -0.11 | 0.32 |
| mid | 78% | 0.12% | 0.12 | 0.33 |
| high | 104% | 0.16% | 0.15 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.089% | -56.8% | 598 |
| NVAX@2004-01-02 | NVAX | 0.071% | 45.0% | 584 |
| ENPH@2012-03-30 | ENPH | 0.062% | 39.6% | 488 |
| STRP@2013-08-01 |  | 0.061% | 39.1% | 162 |
| NVDA@2004-01-02 | NVDA | 0.055% | 35.2% | 1542 |
| CIR@2004-01-02 | CIR | -0.047% | -29.8% | 1120 |
| ZGNX@2010-11-23 | ZGNX | -0.044% | -27.9% | 706 |
| QDEL@2004-01-02 | QDEL | -0.043% | -27.5% | 1444 |
| LSCC@2004-01-02 | LSCC | 0.041% | 25.8% | 1005 |
| INSM@2004-01-02 | INSM | -0.040% | -25.2% | 933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00325 | 230.9% | -0.7511% | -47.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00244 | 172.2% | -0.4203% | -26.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00232 | 151.2% | 0.3506% | 22.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00260 | 112.4% | 0.2919% | 18.6% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00427 | 64.9% | 0.2767% | 17.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00267 | 98.0% | 0.2618% | 16.7% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00361 | -64.7% | -0.2337% | -14.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00272 | -84.5% | 0.2300% | 14.7% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00270 | 81.4% | 0.2200% | 14.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00231 | 87.7% | -0.2022% | -12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.31 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **6,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
