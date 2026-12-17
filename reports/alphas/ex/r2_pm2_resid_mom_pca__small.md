# r2_pm2_resid_mom_pca__small

Main, only the less liquid half of the universe.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.36 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -266% / 15% / 41% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | -0.06 |
| residual Sharpe after momentum and reversal | -0.36 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.01 |
| rank IC x 100 | 0.34 | 0.45 |
| IC t-stat | 3.44 | 3.75 |
| P&L t-stat, gross, unsmoothed | 0.24 | -0.19 |
| Sharpe, gross, best-net half-life | 0.13 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **-0.36** | 0.59 | -0.01 | 0.73 |
| unsmoothed (h0) | 0.08 | -0.52 | 0.64 | 0.00 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.17 | -0.03 | 0.00 | 0.02 | 0.83 | 0.00 | 0.35 | 0.12 | -0.24 | -0.33 | -0.23 | -0.19 | 0.25 | 0.71 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.08 | -1.32% | 1.32% | 10.5% |
| 2 | -0.20 | 0.08 | -0.66% | 0.66% | 5.3% |
| 5 | -0.14 | 0.08 | -0.47% | 0.50% | 4.0% |
| 10 | -0.13 | 0.08 | -0.41% | 0.42% | 3.3% |
| 20 | -0.12 | 0.07 | -0.39% | 0.36% | 2.9% |
| 40 | -0.10 | 0.09 | -0.31% | 0.33% | 2.6% |
| 60 | -0.06 | 0.13 | -0.18% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.31 | 0.30 | 0.30 | 0.30 | 0.32 | 0.32 | 0.31 | 0.30 | 0.28 | 0.30 | 0.31 | 0.31 | 0.31 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.54 | -0.77 | -0.38 | -1.01 | -0.54 | -0.77 |
| 2013 | 0.13 | 0.91 | 0.66 | 0.58 | -0.08 | 0.91 | 0.66 |
| 2014 | 0.37 | 0.29 | 0.05 | 0.53 | -0.14 | 0.29 | 0.05 |
| 2015 | 0.87 | 1.12 | 0.95 | 1.27 | 0.85 | 1.12 | 0.95 |
| 2016 | -0.25 | -2.40 | -2.59 | -2.28 | -2.80 | -2.40 | -2.59 |
| 2017 | 0.57 | 0.87 | 0.68 | 1.15 | 0.63 | 0.87 | 0.68 |
| 2018 | 0.55 | 0.49 | 0.31 | 0.87 | 0.41 | 0.49 | 0.31 |
| 2019 | -0.05 | -0.30 | -0.47 | -1.06 | -1.52 | -0.30 | -0.47 |
| 2020 | 0.31 | -0.44 | -0.59 | -0.70 | -1.00 | -0.44 | -0.59 |
| 2021 | 0.78 | 1.86 | 1.68 | 1.40 | 0.87 | 1.86 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -266% of the gross P&L (15% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.41% against 0.39%).
- Against the market: long side 0.35% a year (Sharpe 0.16), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 89%. Raw: long 8.19%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.01% | 0.01 | 0.64 |
| mid | 83% | 0.33% | 0.20 | 0.35 |
| high | 14% | 0.05% | 0.34 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.089% | 22.7% | 694 |
| OMI@2004-01-02 | OMI | 0.075% | 19.0% | 2366 |
| PLT@2004-01-02 | POLY | -0.055% | -14.0% | 2517 |
| TEN@2004-01-02 | TEN | 0.050% | 12.8% | 1349 |
| FRTA@2016-10-20 | FRTA | 0.050% | 12.8% | 441 |
| ITMN@2004-01-02 |  | -0.050% | -12.6% | 691 |
| OYOG@2004-01-02 | GEOS | 0.047% | 11.9% | 1238 |
| MGNX@2013-10-10 | MGNX | -0.046% | -11.6% | 1650 |
| PTLA@2013-05-22 |  | -0.044% | -11.1% | 1398 |
| AEGR@2010-10-22 | AEGR | 0.043% | 11.0% | 816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00268 | 145.0% | 0.3882% | 9.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00175 | 170.8% | -0.2984% | -7.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00420 | 70.5% | 0.2966% | 7.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00364 | -81.2% | -0.2952% | -7.5% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00292 | 101.1% | 0.2951% | 7.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00165 | 171.6% | -0.2835% | -7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00122 | 230.9% | -0.2816% | -7.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00182 | 146.0% | -0.2663% | -6.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00359 | 66.2% | 0.2374% | 6.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00270 | 87.7% | -0.2365% | -6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -698% of the gross P&L (13% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.33% against 0.25%).
- Against the market: long side 0.23% a year (Sharpe 0.11), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 94%. Raw: long 8.08%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.02% | -0.01 | 0.66 |
| mid | 108% | 0.27% | 0.16 | 0.34 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | -0.060% | -23.7% | 2465 |
| MGNX@2013-10-10 | MGNX | -0.055% | -22.0% | 1560 |
| TROX@2012-06-18 | TROX | 0.053% | 21.2% | 1332 |
| OMI@2004-01-02 | OMI | 0.052% | 20.7% | 2150 |
| AXSM@2015-11-19 | AXSM | 0.051% | 20.4% | 467 |
| PTLA@2013-05-22 | PTLA | -0.049% | -19.7% | 628 |
| OYOG@2004-01-02 | GEOS | 0.049% | 19.4% | 1238 |
| HRIw@2016-06-20 | HRI | 0.049% | 19.4% | 952 |
| BLDP@2004-01-02 | BLDP | 0.048% | 19.1% | 102 |
| TEN@2004-01-02 | TEN | 0.048% | 19.0% | 748 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00196 | 230.9% | -0.4527% | -18.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00327 | 130.0% | -0.4253% | -16.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00293 | 145.0% | 0.4249% | 16.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00213 | 171.6% | -0.3655% | -14.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00355 | 83.0% | -0.2946% | -11.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00341 | -81.2% | -0.2769% | -11.0% | yes |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00396 | 69.6% | 0.2755% | 11.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00188 | 146.0% | -0.2742% | -10.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00313 | 87.3% | 0.2730% | 10.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00125 | 168.1% | -0.2098% | -8.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.41 | -2.13 |

## Trials

Trials in this window, every evaluation counted: **3,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
