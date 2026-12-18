# r2_pm2_resid_mom_pca__small

Main, only the less liquid half of the universe.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.39 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -324% / 15% / 83% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.10 |
| residual Sharpe after momentum and reversal | -0.39 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.01 |
| rank IC x 100 | 0.30 | 0.42 |
| IC t-stat | 3.09 | 3.57 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.29 |
| Sharpe, gross, best-net half-life | 0.10 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **-0.39** | 0.58 | -0.01 | 0.72 |
| unsmoothed (h0) | 0.06 | -0.54 | 0.64 | -0.00 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.18 | -0.03 | 0.01 | -0.00 | 0.82 | -0.01 | 0.34 | 0.12 | -0.28 | -0.34 | -0.21 | -0.31 | 0.22 | 0.71 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.06 | -1.39% | 1.33% | 10.5% |
| 2 | -0.23 | 0.05 | -0.75% | 0.66% | 5.3% |
| 5 | -0.17 | 0.06 | -0.56% | 0.50% | 4.0% |
| 10 | -0.15 | 0.05 | -0.50% | 0.42% | 3.3% |
| 20 | -0.15 | 0.04 | -0.48% | 0.36% | 2.9% |
| 40 | -0.13 | 0.06 | -0.39% | 0.33% | 2.6% |
| 60 | -0.08 | 0.10 | -0.25% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.31 | 0.32 | 0.29 | 0.29 | 0.30 | 0.28 | 0.28 | 0.27 | 0.27 | 0.29 | 0.29 | 0.29 | 0.28 | 0.26 | 0.28 | 0.27 | 0.28 | 0.28 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.53 | -0.76 | -0.48 | -1.11 | -0.53 | -0.76 |
| 2013 | 0.19 | 0.92 | 0.66 | 0.63 | -0.03 | 0.92 | 0.66 |
| 2014 | 0.30 | 0.07 | -0.18 | 0.52 | -0.17 | 0.07 | -0.18 |
| 2015 | 0.85 | 1.16 | 1.00 | 1.31 | 0.88 | 1.16 | 1.00 |
| 2016 | -0.17 | -2.25 | -2.43 | -2.19 | -2.70 | -2.25 | -2.43 |
| 2017 | 0.44 | 0.95 | 0.75 | 1.02 | 0.48 | 0.95 | 0.75 |
| 2018 | 0.51 | 0.39 | 0.20 | 0.91 | 0.43 | 0.39 | 0.20 |
| 2019 | -0.08 | -0.45 | -0.62 | -1.08 | -1.53 | -0.45 | -0.62 |
| 2020 | 0.27 | -0.51 | -0.66 | -0.82 | -1.12 | -0.51 | -0.66 |
| 2021 | 0.70 | 1.94 | 1.76 | 1.48 | 0.95 | 1.94 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: -324% of the gross P&L (15% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.30% against 0.32%).
- Against the market: long side 0.44% a year (Sharpe 0.20), short side -0.12% (Sharpe -0.05; positive = its names lagged the market); long share 136%. Raw: long 8.31%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.63 |
| mid | 80% | 0.26% | 0.16 | 0.35 |
| high | 19% | 0.06% | 0.38 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.090% | 27.7% | 694 |
| OMI@2004-01-02 | OMI | 0.073% | 22.5% | 2366 |
| SCST@2004-01-02 | SAIA | 0.058% | 17.9% | 2517 |
| PLT@2004-01-02 | POLY | -0.055% | -16.9% | 2517 |
| TEN@2004-01-02 | TEN | 0.051% | 15.8% | 1327 |
| FRTA@2016-10-20 | FRTA | 0.050% | 15.5% | 441 |
| AVAN@2008-04-07 | CLDX | 0.049% | 14.9% | 920 |
| MGNX@2013-10-10 | MGNX | -0.048% | -14.6% | 1650 |
| PCYC@2004-01-02 |  | 0.047% | 14.5% | 857 |
| PPC@2009-12-29 | PPC | -0.046% | -14.3% | 2492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00266 | 145.0% | 0.3860% | 11.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00376 | -81.2% | -0.3054% | -9.4% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 230.9% | -0.3016% | -9.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00419 | 70.5% | 0.2958% | 9.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00278 | 101.1% | 0.2808% | 8.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2792% | -8.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00175 | 146.0% | -0.2555% | -7.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00282 | 87.7% | -0.2477% | -7.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00354 | 66.2% | 0.2344% | 7.2% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00309 | -73.5% | -0.2269% | -7.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -948% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.21% against 0.19%).
- Against the market: long side 0.25% a year (Sharpe 0.12), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 134%. Raw: long 8.12%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.02% | -0.01 | 0.65 |
| mid | 113% | 0.21% | 0.12 | 0.35 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | -0.058% | -31.1% | 2465 |
| MGNX@2013-10-10 | MGNX | -0.058% | -30.8% | 1557 |
| SCST@2004-01-02 | SAIA | 0.055% | 29.6% | 2393 |
| PTLA@2013-05-22 | PTLA | -0.053% | -28.4% | 613 |
| AXSM@2015-11-19 | AXSM | 0.052% | 27.8% | 467 |
| TROX@2012-06-18 | TROX | 0.051% | 27.4% | 1332 |
| PPC@2009-12-29 | PPC | -0.051% | -27.2% | 1496 |
| TEN@2004-01-02 | TEN | 0.051% | 27.1% | 744 |
| OMI@2004-01-02 | OMI | 0.050% | 27.0% | 2144 |
| HRIw@2016-06-20 | HRI | 0.050% | 26.9% | 950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00208 | 230.9% | -0.4802% | -25.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00328 | 130.0% | -0.4271% | -22.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00292 | 145.0% | 0.4240% | 22.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00208 | 171.6% | -0.3565% | -19.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00353 | 83.0% | -0.2925% | -15.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00340 | -81.2% | -0.2758% | -14.8% | yes |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00394 | 69.6% | 0.2746% | 14.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00184 | 146.0% | -0.2683% | -14.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00304 | 87.3% | 0.2657% | 14.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00251 | 103.9% | 0.2607% | 14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.40 | -1.36 |

## Trials

Trials in this window, every evaluation counted: **10,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
