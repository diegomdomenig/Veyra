# r2_pm1_resid_mom_beta__w378

T-stat of the residual over 18-1 months (t-378..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.78% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.13 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.42 | 0.12 |
| residual Sharpe after momentum and reversal | 0.29 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.15 |
| rank IC x 100 | 0.83 | 0.98 |
| IC t-stat | 4.31 | 3.81 |
| P&L t-stat, gross, unsmoothed | 1.36 | 0.38 |
| Sharpe, gross, best-net half-life | 0.47 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.04 |
| best-net half-life | 60 | 20 |
| style R² | 0.88 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.29** | 0.80 | 0.01 | 0.79 |
| unsmoothed (h0) | 0.42 | 0.15 | 0.93 | 0.02 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.18 | 0.02 | -0.03 | 0.02 | 0.87 | -0.01 | 0.60 | 0.06 | -0.32 | -0.42 | -0.31 | -0.22 | 0.38 | 0.88 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.42 | 0.58% | 1.03% | 8.2% |
| 2 | 0.25 | 0.42 | 1.10% | 0.52% | 4.1% |
| 5 | 0.28 | 0.43 | 1.23% | 0.40% | 3.2% |
| 10 | 0.30 | 0.43 | 1.28% | 0.34% | 2.7% |
| 20 | 0.31 | 0.44 | 1.33% | 0.31% | 2.4% |
| 40 | 0.33 | 0.46 | 1.36% | 0.29% | 2.3% |
| 60 | 0.34 | 0.47 | 1.39% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.83 | 0.83 | 0.83 | 0.83 | 0.83 | 0.84 | 0.85 | 0.85 | 0.84 | 0.84 | 0.83 | 0.83 | 0.82 | 0.83 | 0.84 | 0.84 | 0.83 | 0.82 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 0.38 | 0.19 | 0.16 | -0.23 | 0.38 | 0.19 |
| 2013 | 0.53 | 0.63 | 0.43 | 0.85 | 0.38 | 0.63 | 0.43 |
| 2014 | 0.66 | 0.88 | 0.67 | 0.84 | 0.36 | 0.88 | 0.67 |
| 2015 | 2.12 | 1.72 | 1.61 | 1.58 | 1.34 | 1.72 | 1.61 |
| 2016 | -0.33 | -1.42 | -1.55 | -1.33 | -1.63 | -1.42 | -1.55 |
| 2017 | 0.85 | 0.98 | 0.80 | 0.78 | 0.37 | 0.98 | 0.80 |
| 2018 | 0.95 | 0.64 | 0.49 | 0.72 | 0.40 | 0.64 | 0.49 |
| 2019 | 0.37 | -0.14 | -0.27 | -0.26 | -0.52 | -0.14 | -0.27 |
| 2020 | 1.42 | 0.90 | 0.80 | 0.46 | 0.27 | 0.90 | 0.80 |
| 2021 | 1.18 | 0.53 | 0.42 | 0.74 | 0.46 | 0.53 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -63% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.99% against 1.93%).
- Against the market: long side 1.14% a year (Sharpe 0.51), short side 0.78% (Sharpe 0.40; positive = its names lagged the market); long share 59%. Raw: long 8.98%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.42% | 0.35 | 0.32 |
| mid | 51% | 0.99% | 0.58 | 0.34 |
| high | 27% | 0.52% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.059% | 3.1% | 989 |
| AMC@2013-12-18 | AMC | -0.044% | -2.3% | 1491 |
| FLGT@2016-09-29 | FLGT | 0.043% | 2.3% | 442 |
| WLT@2004-01-02 | WLT | 0.042% | 2.2% | 670 |
| SDRL@2010-04-15 | SDRL | 0.038% | 2.0% | 1151 |
| SHOP@2015-05-21 | SHOP | 0.038% | 2.0% | 1359 |
| STRP@2013-08-01 |  | 0.038% | 2.0% | 565 |
| AMD@2004-01-02 | AMD | 0.036% | 1.9% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.033% | 1.7% | 2517 |
| RNG@2013-09-27 | RNG | 0.033% | 1.7% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00140 | 188.8% | 0.2647% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00181 | 140.1% | 0.2532% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2208% | 1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00279 | 68.6% | -0.1912% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00190 | 95.2% | -0.1809% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00104 | 170.8% | -0.1776% | -0.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00074 | 229.0% | -0.1700% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00141 | 97.6% | -0.1380% | -0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00046 | 281.1% | 0.1286% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00135 | 92.6% | 0.1250% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -68% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.87% against 1.86%).
- Against the market: long side 1.14% a year (Sharpe 0.48), short side 0.71% (Sharpe 0.33; positive = its names lagged the market); long share 61%. Raw: long 8.98%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.36% | 0.27 | 0.32 |
| mid | 53% | 0.98% | 0.54 | 0.34 |
| high | 28% | 0.52% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.049% | 2.7% | 989 |
| FLGT@2016-09-29 | FLGT | 0.038% | 2.1% | 442 |
| AMC@2013-12-18 | AMC | -0.036% | -1.9% | 1491 |
| SHOP@2015-05-21 | SHOP | 0.036% | 1.9% | 1359 |
| WLT@2004-01-02 | WLT | 0.035% | 1.9% | 670 |
| SDRL@2010-04-15 | SDRL | 0.034% | 1.9% | 1151 |
| NVDA@2004-01-02 | NVDA | 0.034% | 1.8% | 2517 |
| RNG@2013-09-27 | RNG | 0.032% | 1.7% | 1616 |
| HZNP@2011-07-28 | HZNP | 0.030% | 1.6% | 1993 |
| BCEI@2011-12-15 |  | 0.030% | 1.6% | 1524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00155 | 140.1% | 0.2171% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1835% | 1.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00070 | 229.0% | -0.1596% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1382% | -0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00132 | 101.1% | 0.1333% | 0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00047 | 281.1% | 0.1309% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00136 | 95.2% | -0.1296% | -0.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00180 | 70.5% | 0.1269% | 0.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00160 | 76.2% | -0.1217% | -0.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00137 | -85.4% | -0.1167% | -0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.83 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **1,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
