# r2_pm1_resid_mom_beta__mkt

Own beta x market removed, industry left in (12-1 T-stat).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 4.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.10 |
| residual Sharpe after momentum and reversal | 0.17 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.13 |
| rank IC x 100 | 0.91 | 1.04 |
| IC t-stat | 4.57 | 3.93 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.31 |
| Sharpe, gross, best-net half-life | 0.42 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.17** | 0.89 | 0.01 | 0.90 |
| unsmoothed (h0) | 0.40 | 0.15 | 0.97 | 0.00 | 0.97 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.17 | 0.00 | -0.03 | 0.02 | 0.92 | -0.01 | 0.48 | 0.11 | -0.30 | -0.38 | -0.30 | -0.20 | 0.34 | 0.89 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.40 | 0.28% | 1.24% | 9.8% |
| 2 | 0.21 | 0.40 | 0.91% | 0.60% | 4.8% |
| 5 | 0.24 | 0.40 | 1.05% | 0.45% | 3.6% |
| 10 | 0.25 | 0.39 | 1.08% | 0.38% | 3.0% |
| 20 | 0.25 | 0.38 | 1.07% | 0.33% | 2.6% |
| 40 | 0.26 | 0.39 | 1.12% | 0.31% | 2.4% |
| 60 | 0.29 | 0.42 | 1.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.89 | 0.90 | 0.89 | 0.90 | 0.90 | 0.89 | 0.90 | 0.88 | 0.87 | 0.88 | 0.86 | 0.85 | 0.84 | 0.84 | 0.85 | 0.84 | 0.84 | 0.83 | 0.81 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 0.42 | 0.25 | 0.29 | -0.18 | 0.42 | 0.25 |
| 2013 | 0.63 | 0.74 | 0.54 | 0.78 | 0.24 | 0.74 | 0.54 |
| 2014 | 0.64 | 0.30 | 0.09 | 0.59 | 0.06 | 0.30 | 0.09 |
| 2015 | 2.33 | 1.62 | 1.51 | 1.58 | 1.30 | 1.62 | 1.51 |
| 2016 | -0.12 | -1.30 | -1.44 | -1.16 | -1.56 | -1.30 | -1.44 |
| 2017 | 1.10 | 0.93 | 0.77 | 0.97 | 0.56 | 0.93 | 0.77 |
| 2018 | 1.13 | 0.42 | 0.27 | 0.80 | 0.44 | 0.42 | 0.27 |
| 2019 | 0.23 | -0.30 | -0.41 | -0.49 | -0.82 | -0.30 | -0.41 |
| 2020 | 1.25 | 0.58 | 0.48 | 0.13 | -0.07 | 0.58 | 0.48 |
| 2021 | 1.24 | 0.88 | 0.75 | 0.91 | 0.56 | 0.88 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -51% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.79% against 1.77%).
- Against the market: long side 0.94% a year (Sharpe 0.39), short side 0.83% (Sharpe 0.41; positive = its names lagged the market); long share 53%. Raw: long 8.78%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.18% | 0.14 | 0.32 |
| mid | 62% | 1.10% | 0.62 | 0.34 |
| high | 28% | 0.49% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.048% | 2.7% | 695 |
| SHOP@2015-05-21 | SHOP | 0.042% | 2.4% | 1407 |
| AMC@2013-12-18 | AMC | -0.041% | -2.3% | 1491 |
| SDRL@2010-04-15 | SDRL | 0.039% | 2.2% | 1151 |
| ENPH@2012-03-30 | ENPH | 0.039% | 2.2% | 989 |
| INHX@2004-06-04 |  | 0.036% | 2.0% | 40 |
| GNRC@2010-02-11 | GNRC | 0.035% | 2.0% | 2517 |
| BLDP@2004-01-02 | BLDP | 0.034% | 1.9% | 525 |
| CCw@2015-06-19 | CC | 0.034% | 1.9% | 1385 |
| AMD@2004-01-02 | AMD | 0.034% | 1.9% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00247 | 140.1% | 0.3455% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00174 | 145.0% | 0.2524% | 1.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00212 | 87.3% | 0.1850% | 1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00214 | -81.2% | -0.1741% | -1.0% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00167 | 101.1% | 0.1693% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00237 | 70.5% | 0.1674% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00170 | 97.6% | -0.1663% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00183 | 87.7% | -0.1607% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1563% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00078 | 170.8% | -0.1338% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -74% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.76% against 1.77%).
- Against the market: long side 1.09% a year (Sharpe 0.45), short side 0.68% (Sharpe 0.32; positive = its names lagged the market); long share 62%. Raw: long 8.93%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.06 | 0.32 |
| mid | 65% | 1.16% | 0.64 | 0.34 |
| high | 31% | 0.54% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCw@2015-06-19 | CC | 0.042% | 2.4% | 1385 |
| AXSM@2015-11-19 | AXSM | 0.040% | 2.3% | 695 |
| SHOP@2015-05-21 | SHOP | 0.038% | 2.2% | 1407 |
| TROX@2012-06-18 | TROX | 0.035% | 2.0% | 1658 |
| ARIA@2004-01-02 |  | 0.035% | 2.0% | 1257 |
| SDRL@2010-04-15 | SDRL | 0.033% | 1.9% | 1151 |
| LL@2007-11-09 | LL | 0.033% | 1.9% | 2075 |
| TGTX@2013-05-30 | TGTX | 0.033% | 1.8% | 1558 |
| ENPH@2012-03-30 | ENPH | 0.032% | 1.8% | 989 |
| NVDA@2004-01-02 | NVDA | 0.032% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00202 | 140.1% | 0.2824% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00151 | 145.0% | 0.2194% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2018% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00141 | 130.0% | -0.1838% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00173 | 97.6% | -0.1687% | -1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00188 | -81.2% | -0.1524% | -0.9% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1397% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00159 | 87.3% | 0.1392% | 0.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00196 | 69.6% | 0.1367% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00159 | 83.0% | -0.1320% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.92 | 1.23 |

## Trials

Trials in this window, every evaluation counted: **1,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
