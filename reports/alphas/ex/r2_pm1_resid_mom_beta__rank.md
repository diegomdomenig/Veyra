# r2_pm1_resid_mom_beta__rank

Main, ranked instead of z-scored.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.12 |
| residual Sharpe after momentum and reversal | 0.14 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.14 |
| rank IC x 100 | 0.88 | 0.98 |
| IC t-stat | 4.55 | 3.91 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.40 |
| Sharpe, gross, best-net half-life | 0.41 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.14** | 0.84 | 0.01 | 0.90 |
| unsmoothed (h0) | 0.41 | 0.24 | 0.90 | -0.00 | 0.98 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.19 | 0.01 | -0.03 | -0.00 | 0.91 | -0.02 | 0.46 | 0.11 | -0.37 | -0.40 | -0.28 | -0.33 | 0.32 | 0.89 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.41 | 0.27% | 1.17% | 9.3% |
| 2 | 0.20 | 0.40 | 0.84% | 0.58% | 4.6% |
| 5 | 0.23 | 0.40 | 0.96% | 0.44% | 3.5% |
| 10 | 0.24 | 0.39 | 0.97% | 0.37% | 2.9% |
| 20 | 0.23 | 0.38 | 0.95% | 0.33% | 2.6% |
| 40 | 0.24 | 0.38 | 0.98% | 0.30% | 2.4% |
| 60 | 0.27 | 0.41 | 1.09% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.85 | 0.84 | 0.84 | 0.83 | 0.82 | 0.81 | 0.80 | 0.81 | 0.81 | 0.81 | 0.79 | 0.78 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 0.58 | 0.39 | 0.44 | -0.03 | 0.58 | 0.39 |
| 2013 | 0.62 | 0.77 | 0.56 | 0.72 | 0.18 | 0.77 | 0.56 |
| 2014 | 0.61 | 0.37 | 0.15 | 0.58 | 0.03 | 0.37 | 0.15 |
| 2015 | 2.27 | 1.54 | 1.43 | 1.51 | 1.24 | 1.54 | 1.43 |
| 2016 | -0.05 | -1.40 | -1.54 | -1.11 | -1.52 | -1.40 | -1.54 |
| 2017 | 1.08 | 0.79 | 0.62 | 0.82 | 0.38 | 0.79 | 0.62 |
| 2018 | 1.12 | 0.51 | 0.35 | 0.91 | 0.53 | 0.51 | 0.35 |
| 2019 | 0.13 | -0.41 | -0.53 | -0.56 | -0.89 | -0.41 | -0.53 |
| 2020 | 1.12 | 0.62 | 0.52 | 0.12 | -0.09 | 0.62 | 0.52 |
| 2021 | 1.17 | 0.89 | 0.76 | 1.09 | 0.71 | 0.89 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.62% against 1.64%).
- Against the market: long side 0.94% a year (Sharpe 0.43), short side 0.70% (Sharpe 0.36; positive = its names lagged the market); long share 57%. Raw: long 8.80%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.21% | 0.17 | 0.32 |
| mid | 61% | 1.01% | 0.58 | 0.34 |
| high | 26% | 0.42% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.039% | 2.4% | 989 |
| AXSM@2015-11-19 | AXSM | 0.039% | 2.4% | 695 |
| AMC@2013-12-18 | AMC | -0.037% | -2.3% | 1491 |
| FLGT@2016-09-29 | FLGT | 0.036% | 2.2% | 442 |
| WLT@2004-01-02 | WLT | 0.034% | 2.1% | 670 |
| EHTH@2006-10-13 | EHTH | 0.034% | 2.1% | 1824 |
| SDRL@2010-04-15 | SDRL | 0.033% | 2.0% | 1151 |
| BCEI@2011-12-15 |  | 0.033% | 2.0% | 1590 |
| AMD@2004-01-02 | AMD | 0.032% | 2.0% | 1532 |
| AVII@2004-01-02 | SRPT | 0.032% | 2.0% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00213 | 140.1% | 0.2983% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00129 | 145.0% | 0.1875% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1850% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1504% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00171 | 85.8% | -0.1470% | -0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00173 | -81.2% | -0.1403% | -0.9% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00193 | 70.5% | 0.1364% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00152 | 87.3% | 0.1327% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00137 | 95.2% | -0.1306% | -0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00127 | 101.1% | 0.1287% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -63% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.62% against 1.68%).
- Against the market: long side 1.02% a year (Sharpe 0.46), short side 0.67% (Sharpe 0.33; positive = its names lagged the market); long share 60%. Raw: long 8.88%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.10% | 0.08 | 0.32 |
| mid | 64% | 1.08% | 0.63 | 0.34 |
| high | 30% | 0.50% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.033% | 2.0% | 695 |
| ENPH@2012-03-30 | ENPH | 0.032% | 1.9% | 989 |
| TGTX@2013-05-30 | TGTX | 0.032% | 1.9% | 1579 |
| LL@2007-11-09 | LL | 0.032% | 1.9% | 2075 |
| SCST@2004-01-02 | SAIA | 0.031% | 1.9% | 2517 |
| ARIA@2004-01-02 |  | 0.031% | 1.9% | 1257 |
| FLGT@2016-09-29 | FLGT | 0.029% | 1.7% | 442 |
| BCEI@2011-12-15 |  | 0.029% | 1.7% | 1590 |
| CCw@2015-06-19 | CC | 0.029% | 1.7% | 1385 |
| SHOP@2015-05-21 | SHOP | 0.028% | 1.6% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00171 | 140.1% | 0.2391% | 1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00084 | 199.7% | 0.1679% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1542% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1536% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1418% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1218% | -0.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00144 | -81.2% | -0.1171% | -0.7% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1137% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00066 | 171.6% | -0.1134% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00073 | 146.0% | -0.1066% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.94 | 1.13 |

## Trials

Trials in this window, every evaluation counted: **8,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
