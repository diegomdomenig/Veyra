# r2_pm2_resid_mom_pca__fmom

Loadings at the last refit x in-window factor returns over 12-1, T-stat (factor momentum).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 4.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.18 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.16 |
| residual Sharpe after momentum and reversal | 0.37 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.21 |
| rank IC x 100 | 0.83 | 1.01 |
| IC t-stat | 4.17 | 3.61 |
| P&L t-stat, gross, unsmoothed | 1.59 | 0.50 |
| Sharpe, gross, best-net half-life | 0.53 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.37** | 0.81 | 0.02 | 0.68 |
| unsmoothed (h0) | 0.48 | 0.24 | 0.91 | 0.06 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.17 | 0.14 | 0.02 | -0.03 | 0.02 | 0.78 | -0.01 | 0.53 | 0.08 | -0.30 | -0.39 | -0.31 | -0.19 | 0.37 | 0.72 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.48 | 1.39% | 0.61% | 4.8% |
| 2 | 0.33 | 0.49 | 1.52% | 0.50% | 3.9% |
| 5 | 0.34 | 0.49 | 1.58% | 0.44% | 3.5% |
| 10 | 0.34 | 0.48 | 1.58% | 0.39% | 3.1% |
| 20 | 0.36 | 0.49 | 1.61% | 0.35% | 2.7% |
| 40 | 0.38 | 0.51 | 1.71% | 0.32% | 2.5% |
| 60 | 0.41 | 0.53 | 1.82% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.82 | 0.82 | 0.83 | 0.83 | 0.84 | 0.84 | 0.85 | 0.84 | 0.82 | 0.84 | 0.81 | 0.80 | 0.79 | 0.77 | 0.77 | 0.78 | 0.77 | 0.78 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 0.92 | 0.69 | 0.77 | 0.46 | 0.92 | 0.69 |
| 2013 | 0.71 | 1.19 | 0.96 | 1.07 | 0.75 | 1.19 | 0.96 |
| 2014 | 0.30 | -0.13 | -0.35 | 0.19 | -0.14 | -0.13 | -0.35 |
| 2015 | 2.26 | 2.28 | 2.17 | 1.94 | 1.79 | 2.28 | 2.17 |
| 2016 | -0.06 | -0.74 | -0.86 | -0.63 | -0.85 | -0.74 | -0.86 |
| 2017 | 0.51 | 0.39 | 0.19 | 0.49 | 0.22 | 0.39 | 0.19 |
| 2018 | 0.82 | 1.03 | 0.87 | 0.95 | 0.72 | 1.03 | 0.87 |
| 2019 | 0.68 | -0.25 | -0.38 | -0.28 | -0.46 | -0.25 | -0.38 |
| 2020 | 1.32 | 0.83 | 0.74 | 0.49 | 0.38 | 0.83 | 0.74 |
| 2021 | 0.95 | 0.15 | 0.04 | 0.19 | 0.01 | 0.15 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -22% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.46% against 2.38%).
- Against the market: long side 1.21% a year (Sharpe 0.47), short side 1.16% (Sharpe 0.53; positive = its names lagged the market); long share 51%. Raw: long 9.05%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.39% | 0.28 | 0.33 |
| mid | 50% | 1.18% | 0.68 | 0.33 |
| high | 34% | 0.81% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.099% | -4.2% | 2285 |
| STRP@2013-08-01 |  | 0.056% | 2.4% | 565 |
| AMC@2013-12-18 | AMC | -0.051% | -2.2% | 1491 |
| TROX@2012-06-18 | TROX | 0.051% | 2.1% | 1658 |
| MRNA@2018-12-07 | MRNA | -0.045% | -1.9% | 525 |
| GPRO@2014-06-26 | GPRO | 0.039% | 1.6% | 1244 |
| WTW@2004-01-02 | WW | 0.039% | 1.6% | 2411 |
| SHOP@2015-05-21 | SHOP | 0.038% | 1.6% | 1407 |
| CCw@2015-06-19 | CC | 0.037% | 1.6% | 1385 |
| ZONA@2004-01-02 | RPRX | 0.037% | 1.6% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00194 | 145.0% | 0.2819% | 1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00348 | 68.6% | -0.2386% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2320% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00219 | 95.2% | -0.2088% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2006% | -0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00243 | -81.2% | 0.1972% | 0.8% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00189 | 103.9% | -0.1969% | -0.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00373 | 46.8% | -0.1744% | -0.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00221 | 76.3% | 0.1689% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1666% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -33% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.37% against 2.25%).
- Against the market: long side 1.00% a year (Sharpe 0.38), short side 1.23% (Sharpe 0.53; positive = its names lagged the market); long share 45%. Raw: long 8.84%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.36% | 0.24 | 0.33 |
| mid | 49% | 1.10% | 0.62 | 0.34 |
| high | 35% | 0.79% | 0.37 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -4.1% | 2285 |
| TROX@2012-06-18 | TROX | 0.045% | 2.0% | 1658 |
| LE@2014-04-07 | LE | 0.037% | 1.7% | 1701 |
| TCK@2006-06-29 | TECK | 0.036% | 1.6% | 2434 |
| KRA@2009-12-17 | KRA | -0.036% | -1.6% | 2517 |
| CCw@2015-06-19 | CC | 0.036% | 1.6% | 1385 |
| TDW@2004-01-02 | TDW | 0.034% | 1.5% | 1465 |
| PBYI@2012-10-19 | PBYI | -0.034% | -1.5% | 1972 |
| EROS@2013-11-13 | EROS | -0.034% | -1.5% | 963 |
| MRNA@2018-12-07 | MRNA | -0.033% | -1.5% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3527% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00300 | 103.9% | -0.3117% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00136 | 168.1% | -0.2281% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1963% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00187 | 97.6% | -0.1827% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00148 | 112.4% | -0.1661% | -0.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00190 | -85.4% | -0.1626% | -0.7% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00216 | 71.9% | -0.1555% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00176 | 87.7% | -0.1544% | -0.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00194 | 76.3% | 0.1483% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.78 | 1.25 |

## Trials

Trials in this window, every evaluation counted: **3,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
