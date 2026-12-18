# r2_pm1_resid_mom_beta__mkt

Own beta x market removed, industry left in (12-1 T-stat).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.09 |
| residual Sharpe after momentum and reversal | 0.15 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.13 |
| rank IC x 100 | 0.89 | 1.02 |
| IC t-stat | 4.51 | 3.89 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.30 |
| Sharpe, gross, best-net half-life | 0.41 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.89 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.15** | 0.88 | 0.01 | 0.90 |
| unsmoothed (h0) | 0.40 | 0.16 | 0.97 | 0.00 | 0.97 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.19 | 0.01 | -0.03 | -0.00 | 0.91 | -0.02 | 0.47 | 0.11 | -0.37 | -0.39 | -0.29 | -0.33 | 0.31 | 0.89 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.40 | 0.27% | 1.24% | 9.9% |
| 2 | 0.20 | 0.40 | 0.90% | 0.61% | 4.8% |
| 5 | 0.24 | 0.40 | 1.05% | 0.45% | 3.6% |
| 10 | 0.24 | 0.39 | 1.07% | 0.38% | 3.0% |
| 20 | 0.24 | 0.38 | 1.05% | 0.33% | 2.6% |
| 40 | 0.26 | 0.39 | 1.09% | 0.31% | 2.4% |
| 60 | 0.28 | 0.41 | 1.20% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.87 | 0.88 | 0.87 | 0.88 | 0.88 | 0.88 | 0.88 | 0.86 | 0.86 | 0.86 | 0.85 | 0.83 | 0.82 | 0.82 | 0.83 | 0.83 | 0.83 | 0.82 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.43 | 0.26 | 0.28 | -0.18 | 0.43 | 0.26 |
| 2013 | 0.64 | 0.66 | 0.46 | 0.70 | 0.16 | 0.66 | 0.46 |
| 2014 | 0.58 | 0.27 | 0.06 | 0.62 | 0.09 | 0.27 | 0.06 |
| 2015 | 2.35 | 1.67 | 1.56 | 1.63 | 1.35 | 1.67 | 1.56 |
| 2016 | -0.06 | -1.27 | -1.40 | -1.11 | -1.52 | -1.27 | -1.40 |
| 2017 | 1.08 | 1.01 | 0.85 | 0.96 | 0.55 | 1.01 | 0.85 |
| 2018 | 1.11 | 0.38 | 0.23 | 0.78 | 0.42 | 0.38 | 0.23 |
| 2019 | 0.18 | -0.34 | -0.46 | -0.55 | -0.87 | -0.34 | -0.46 |
| 2020 | 1.19 | 0.53 | 0.43 | 0.10 | -0.10 | 0.53 | 0.43 |
| 2021 | 1.22 | 0.92 | 0.79 | 0.96 | 0.60 | 0.92 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -55% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.75% against 1.75%).
- Against the market: long side 0.96% a year (Sharpe 0.39), short side 0.79% (Sharpe 0.40; positive = its names lagged the market); long share 55%. Raw: long 8.82%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.21% | 0.17 | 0.32 |
| mid | 62% | 1.09% | 0.60 | 0.35 |
| high | 26% | 0.45% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.048% | 2.7% | 695 |
| AMC@2013-12-18 | AMC | -0.042% | -2.4% | 1491 |
| PCYC@2004-01-02 |  | 0.042% | 2.4% | 857 |
| SHOP@2015-05-21 | SHOP | 0.041% | 2.3% | 1407 |
| SDRL@2010-04-15 | SDRL | 0.040% | 2.3% | 1151 |
| ENPH@2012-03-30 | ENPH | 0.039% | 2.2% | 989 |
| INHX@2004-06-04 |  | 0.035% | 2.0% | 40 |
| GNRC@2010-02-11 | GNRC | 0.035% | 2.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.034% | 2.0% | 1532 |
| CCw@2015-06-19 | CC | 0.034% | 1.9% | 1385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00240 | 140.1% | 0.3357% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2549% | 1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00208 | 87.3% | 0.1817% | 1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00221 | -81.2% | -0.1795% | -1.0% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00166 | 101.1% | 0.1680% | 1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00234 | 70.5% | 0.1652% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00169 | 97.6% | -0.1649% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00184 | 87.7% | -0.1617% | -0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00142 | 95.2% | -0.1355% | -0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00154 | 85.8% | -0.1323% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -70% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.72% against 1.76%).
- Against the market: long side 1.10% a year (Sharpe 0.45), short side 0.66% (Sharpe 0.31; positive = its names lagged the market); long share 63%. Raw: long 8.97%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.12% | 0.09 | 0.32 |
| mid | 64% | 1.13% | 0.62 | 0.34 |
| high | 30% | 0.52% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCw@2015-06-19 | CC | 0.042% | 2.4% | 1385 |
| AXSM@2015-11-19 | AXSM | 0.040% | 2.2% | 695 |
| PCYC@2004-01-02 |  | 0.040% | 2.2% | 857 |
| SHOP@2015-05-21 | SHOP | 0.037% | 2.1% | 1407 |
| ARIA@2004-01-02 |  | 0.035% | 2.0% | 1257 |
| SDRL@2010-04-15 | SDRL | 0.034% | 2.0% | 1151 |
| TROX@2012-06-18 | TROX | 0.034% | 1.9% | 1658 |
| LL@2007-11-09 | LL | 0.033% | 1.9% | 2075 |
| TGTX@2013-05-30 | TGTX | 0.033% | 1.9% | 1579 |
| ENPH@2012-03-30 | ENPH | 0.032% | 1.8% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00196 | 140.1% | 0.2743% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00152 | 145.0% | 0.2201% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 230.9% | -0.2057% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00143 | 130.0% | -0.1857% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00172 | 97.6% | -0.1679% | -1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00190 | -81.2% | -0.1539% | -0.9% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00159 | 87.3% | 0.1387% | 0.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00195 | 69.6% | 0.1361% | 0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00158 | 83.0% | -0.1307% | -0.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00182 | 70.5% | 0.1288% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.91 | 1.24 |

## Trials

Trials in this window, every evaluation counted: **7,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
