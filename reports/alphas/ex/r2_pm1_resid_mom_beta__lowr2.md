# r2_pm1_resid_mom_beta__lowr2

Main, only the half with low R^2 on market+industry.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 17% / 18% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0092 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.54% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 1.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.20 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.41 | 0.18 |
| residual Sharpe after momentum and reversal | 0.17 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.22 |
| rank IC x 100 | 0.63 | 0.72 |
| IC t-stat | 4.43 | 3.84 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.56 |
| Sharpe, gross, best-net half-life | 0.43 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.17** | 1.00 | 0.03 | 0.84 |
| unsmoothed (h0) | 0.41 | 0.13 | 1.14 | 0.01 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.10 | 0.20 | -0.01 | -0.03 | 0.06 | 0.90 | -0.03 | 0.49 | 0.07 | -0.28 | -0.38 | -0.30 | -0.20 | 0.32 | 0.87 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.41 | 0.54% | 1.39% | 11.1% |
| 2 | 0.23 | 0.41 | 1.24% | 0.72% | 5.7% |
| 5 | 0.27 | 0.42 | 1.42% | 0.54% | 4.3% |
| 10 | 0.28 | 0.42 | 1.47% | 0.45% | 3.6% |
| 20 | 0.28 | 0.41 | 1.44% | 0.40% | 3.1% |
| 40 | 0.29 | 0.41 | 1.47% | 0.36% | 2.9% |
| 60 | 0.31 | 0.43 | 1.54% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.64 | 0.65 | 0.64 | 0.65 | 0.65 | 0.64 | 0.64 | 0.64 | 0.64 | 0.63 | 0.63 | 0.61 | 0.59 | 0.60 | 0.60 | 0.61 | 0.60 | 0.59 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.59 | 0.43 | 0.45 | 0.05 | 0.59 | 0.43 |
| 2013 | 0.53 | 0.88 | 0.71 | 0.92 | 0.47 | 0.88 | 0.71 |
| 2014 | 0.44 | 0.36 | 0.18 | 0.72 | 0.26 | 0.36 | 0.18 |
| 2015 | 1.51 | 1.12 | 1.02 | 1.01 | 0.76 | 1.12 | 1.02 |
| 2016 | 0.11 | -1.21 | -1.33 | -1.11 | -1.48 | -1.21 | -1.33 |
| 2017 | 0.81 | 0.94 | 0.80 | 1.07 | 0.71 | 0.94 | 0.80 |
| 2018 | 0.73 | 0.69 | 0.55 | 0.88 | 0.53 | 0.69 | 0.55 |
| 2019 | 0.10 | -0.11 | -0.22 | -0.46 | -0.77 | -0.11 | -0.22 |
| 2020 | 0.82 | 0.77 | 0.67 | 0.21 | 0.01 | 0.77 | 0.67 |
| 2021 | 0.83 | 0.37 | 0.26 | 0.72 | 0.43 | 0.37 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -51% of the gross P&L (17% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 2.24% against 2.14%).
- Against the market: long side 0.67% a year (Sharpe 0.17), short side 1.48% (Sharpe 0.62; positive = its names lagged the market); long share 31%. Raw: long 8.50%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.32% | 0.18 | 0.36 |
| mid | 54% | 1.16% | 0.52 | 0.34 |
| high | 31% | 0.65% | 0.34 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.075% | 3.5% | 989 |
| SDRL@2010-04-15 | SDRL | 0.072% | 3.4% | 1151 |
| AXSM@2015-11-19 | AXSM | 0.063% | 3.0% | 695 |
| INHX@2004-06-04 |  | 0.062% | 2.9% | 40 |
| AMC@2013-12-18 | AMC | -0.060% | -2.8% | 1491 |
| EHTH@2006-10-13 | EHTH | 0.058% | 2.7% | 1802 |
| SHOP@2015-05-21 | SHOP | 0.058% | 2.7% | 1407 |
| AMD@2004-01-02 | AMD | 0.057% | 2.7% | 1532 |
| BLDP@2004-01-02 | BLDP | 0.056% | 2.6% | 525 |
| FSLR@2006-11-17 | FSLR | -0.053% | -2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00423 | 140.1% | 0.5922% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00280 | 145.0% | 0.4059% | 1.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00392 | -81.2% | -0.3180% | -1.5% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00301 | 97.6% | -0.2939% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00140 | 199.7% | 0.2793% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 230.9% | -0.2738% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00313 | 87.3% | 0.2735% | 1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00255 | 101.1% | 0.2576% | 1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00102 | 229.0% | -0.2342% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00267 | 87.7% | -0.2339% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -62% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.24% against 2.18%).
- Against the market: long side 0.85% a year (Sharpe 0.21), short side 1.35% (Sharpe 0.50; positive = its names lagged the market); long share 39%. Raw: long 8.67%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.36 |
| mid | 55% | 1.20% | 0.52 | 0.34 |
| high | 44% | 0.97% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.073% | 3.3% | 853 |
| SDRL@2010-04-15 | SDRL | 0.069% | 3.2% | 676 |
| TGTX@2013-05-30 | TGTX | 0.065% | 3.0% | 1198 |
| AEGR@2010-10-22 | AEGR | 0.062% | 2.9% | 813 |
| TROX@2012-06-18 | TROX | 0.056% | 2.6% | 1591 |
| SHOP@2015-05-21 | SHOP | 0.055% | 2.5% | 1255 |
| INHX@2004-06-04 |  | 0.053% | 2.4% | 40 |
| SODA@2010-11-03 |  | 0.053% | 2.4% | 1761 |
| TCK@2006-06-29 | TECK | 0.051% | 2.4% | 1940 |
| BLDP@2004-01-02 | BLDP | 0.050% | 2.3% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00364 | 140.1% | 0.5096% | 2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00272 | 145.0% | 0.3945% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00156 | 230.9% | -0.3605% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00257 | 130.0% | -0.3344% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00376 | -81.2% | -0.3056% | -1.4% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00303 | 97.6% | -0.2953% | -1.4% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00156 | 188.8% | -0.2950% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00142 | 199.7% | 0.2839% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2733% | -1.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00355 | 69.2% | 0.2453% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.62 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **1,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
