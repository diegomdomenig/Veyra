# r2_pm1_resid_mom_beta

T-stat of the beta+industry residual over t-252..t-22, z (catalogue main).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.12 |
| residual Sharpe after momentum and reversal | 0.15 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.14 |
| rank IC x 100 | 0.90 | 1.01 |
| IC t-stat | 4.64 | 3.96 |
| P&L t-stat, gross, unsmoothed | 1.32 | 0.39 |
| Sharpe, gross, best-net half-life | 0.41 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.15** | 0.89 | 0.01 | 0.90 |
| unsmoothed (h0) | 0.40 | 0.14 | 0.98 | -0.00 | 0.97 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.17 | -0.00 | -0.03 | 0.02 | 0.92 | -0.01 | 0.48 | 0.10 | -0.30 | -0.39 | -0.30 | -0.20 | 0.34 | 0.89 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.40 | 0.30% | 1.23% | 9.8% |
| 2 | 0.21 | 0.39 | 0.92% | 0.60% | 4.8% |
| 5 | 0.24 | 0.39 | 1.06% | 0.45% | 3.6% |
| 10 | 0.25 | 0.39 | 1.09% | 0.38% | 3.0% |
| 20 | 0.25 | 0.38 | 1.07% | 0.33% | 2.6% |
| 40 | 0.26 | 0.39 | 1.11% | 0.31% | 2.4% |
| 60 | 0.28 | 0.41 | 1.21% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.89 | 0.89 | 0.88 | 0.89 | 0.89 | 0.88 | 0.89 | 0.87 | 0.86 | 0.87 | 0.86 | 0.84 | 0.83 | 0.83 | 0.84 | 0.84 | 0.83 | 0.82 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 0.57 | 0.40 | 0.44 | -0.02 | 0.57 | 0.40 |
| 2013 | 0.61 | 0.81 | 0.61 | 0.76 | 0.23 | 0.81 | 0.61 |
| 2014 | 0.68 | 0.43 | 0.22 | 0.65 | 0.14 | 0.43 | 0.22 |
| 2015 | 2.29 | 1.52 | 1.41 | 1.49 | 1.23 | 1.52 | 1.41 |
| 2016 | -0.10 | -1.41 | -1.54 | -1.21 | -1.61 | -1.41 | -1.54 |
| 2017 | 1.08 | 0.70 | 0.54 | 0.84 | 0.43 | 0.70 | 0.54 |
| 2018 | 1.15 | 0.54 | 0.39 | 0.88 | 0.51 | 0.54 | 0.39 |
| 2019 | 0.16 | -0.36 | -0.48 | -0.55 | -0.87 | -0.36 | -0.48 |
| 2020 | 1.22 | 0.66 | 0.56 | 0.15 | -0.05 | 0.66 | 0.56 |
| 2021 | 1.22 | 0.79 | 0.66 | 0.92 | 0.57 | 0.79 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -66% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.79% against 1.76%).
- Against the market: long side 0.93% a year (Sharpe 0.39), short side 0.83% (Sharpe 0.40; positive = its names lagged the market); long share 53%. Raw: long 8.77%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.22% | 0.17 | 0.32 |
| mid | 59% | 1.04% | 0.58 | 0.34 |
| high | 28% | 0.50% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.042% | 2.4% | 989 |
| WLT@2004-01-02 | WLT | 0.040% | 2.3% | 670 |
| AXSM@2015-11-19 | AXSM | 0.040% | 2.3% | 695 |
| AMC@2013-12-18 | AMC | -0.039% | -2.2% | 1491 |
| SHOP@2015-05-21 | SHOP | 0.038% | 2.2% | 1407 |
| SDRL@2010-04-15 | SDRL | 0.037% | 2.1% | 1151 |
| NVDA@2004-01-02 | NVDA | 0.037% | 2.1% | 2517 |
| BCEI@2011-12-15 |  | 0.036% | 2.0% | 1590 |
| INHX@2004-06-04 |  | 0.035% | 2.0% | 40 |
| AMD@2004-01-02 | AMD | 0.035% | 2.0% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00240 | 140.1% | 0.3361% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00155 | 145.0% | 0.2242% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1805% | 1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00211 | -81.2% | -0.1716% | -1.0% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00178 | 87.3% | 0.1550% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1458% | -0.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00200 | 70.5% | 0.1411% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00144 | 97.6% | -0.1410% | -0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00138 | 101.1% | 0.1394% | 0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00158 | 85.8% | -0.1357% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -82% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.77% against 1.79%).
- Against the market: long side 1.06% a year (Sharpe 0.44), short side 0.73% (Sharpe 0.33; positive = its names lagged the market); long share 59%. Raw: long 8.90%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.09% | 0.06 | 0.32 |
| mid | 63% | 1.13% | 0.62 | 0.34 |
| high | 32% | 0.57% | 0.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.039% | 2.2% | 2075 |
| NVDA@2004-01-02 | NVDA | 0.037% | 2.0% | 2517 |
| ARIA@2004-01-02 |  | 0.035% | 2.0% | 1257 |
| TGTX@2013-05-30 | TGTX | 0.035% | 2.0% | 1558 |
| ENPH@2012-03-30 | ENPH | 0.035% | 2.0% | 989 |
| SHOP@2015-05-21 | SHOP | 0.034% | 1.9% | 1407 |
| AXSM@2015-11-19 | AXSM | 0.033% | 1.8% | 695 |
| AEGR@2010-10-22 | AEGR | 0.032% | 1.8% | 817 |
| CCw@2015-06-19 | CC | 0.032% | 1.8% | 1385 |
| SDRL@2010-04-15 | SDRL | 0.031% | 1.8% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00194 | 140.1% | 0.2717% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1960% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1860% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00133 | 130.0% | -0.1728% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00082 | 199.7% | 0.1641% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00187 | -81.2% | -0.1514% | -0.8% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00138 | 97.6% | -0.1351% | -0.8% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00070 | 188.8% | -0.1323% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00089 | 146.0% | -0.1296% | -0.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00180 | 69.6% | 0.1255% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.96 | 1.14 |

## Trials

Trials in this window, every evaluation counted: **1,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
