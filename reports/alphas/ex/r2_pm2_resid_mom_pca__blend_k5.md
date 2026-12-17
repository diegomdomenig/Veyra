# r2_pm2_resid_mom_pca__blend_k5

z(residual side) + z(factor side), 12-1 T-stats, 5 factors.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.24 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.95% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.23 |
| residual Sharpe after momentum and reversal | 0.32 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.26 |
| rank IC x 100 | 0.91 | 1.17 |
| IC t-stat | 4.24 | 4.03 |
| P&L t-stat, gross, unsmoothed | 1.50 | 0.73 |
| Sharpe, gross, best-net half-life | 0.46 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.11 |
| best-net half-life | 5 | 5 |
| style R² | 0.85 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.32** | 0.99 | 0.00 | 0.91 |
| unsmoothed (h0) | 0.46 | 0.32 | 0.99 | 0.00 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | 0.08 | 0.02 | -0.02 | -0.03 | 0.89 | 0.01 | 0.36 | 0.21 | -0.27 | -0.35 | -0.28 | -0.15 | 0.27 | 0.85 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.46 | 0.64% | 1.27% | 10.1% |
| 2 | 0.27 | 0.46 | 1.28% | 0.61% | 4.9% |
| 5 | 0.30 | 0.46 | 1.42% | 0.46% | 3.6% |
| 10 | 0.30 | 0.44 | 1.39% | 0.38% | 3.0% |
| 20 | 0.27 | 0.40 | 1.26% | 0.34% | 2.7% |
| 40 | 0.27 | 0.39 | 1.22% | 0.31% | 2.5% |
| 60 | 0.29 | 0.41 | 1.30% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.88 | 0.90 | 0.89 | 0.89 | 0.89 | 0.90 | 0.91 | 0.90 | 0.88 | 0.89 | 0.88 | 0.87 | 0.86 | 0.86 | 0.86 | 0.86 | 0.86 | 0.84 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 0.34 | -0.15 | 0.34 | -0.15 | 0.43 | 0.21 |
| 2013 | 0.80 | 1.09 | 0.61 | 1.09 | 0.61 | 1.15 | 0.92 |
| 2014 | 0.56 | 0.45 | -0.05 | 0.45 | -0.05 | 0.12 | -0.11 |
| 2015 | 2.48 | 1.73 | 1.48 | 1.73 | 1.48 | 1.76 | 1.64 |
| 2016 | 0.02 | -0.80 | -1.21 | -0.80 | -1.21 | -0.96 | -1.14 |
| 2017 | 0.96 | 0.70 | 0.28 | 0.70 | 0.28 | 0.54 | 0.35 |
| 2018 | 1.04 | 1.15 | 0.70 | 1.15 | 0.70 | 0.95 | 0.75 |
| 2019 | 0.36 | -0.38 | -0.69 | -0.38 | -0.69 | -0.40 | -0.54 |
| 2020 | 1.22 | 0.41 | 0.22 | 0.41 | 0.22 | 0.59 | 0.49 |
| 2021 | 0.93 | 0.26 | -0.06 | 0.26 | -0.06 | 0.37 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -32% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 2.15% against 2.16%).
- Against the market: long side 1.24% a year (Sharpe 0.49), short side 0.90% (Sharpe 0.39; positive = its names lagged the market); long share 58%. Raw: long 9.09%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.14% | 0.10 | 0.32 |
| mid | 50% | 1.09% | 0.59 | 0.34 |
| high | 43% | 0.94% | 0.43 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.056% | 2.6% | 442 |
| TROX@2012-06-18 | TROX | 0.046% | 2.1% | 1502 |
| BLNK@2018-02-14 | BLNK | 0.046% | 2.1% | 336 |
| SHOP@2015-05-21 | SHOP | 0.043% | 2.0% | 1251 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.0% | 989 |
| SDRL@2010-04-15 | SDRL | 0.042% | 1.9% | 1151 |
| GNRC@2010-02-11 | GNRC | 0.036% | 1.7% | 2517 |
| KRA@2009-12-17 | KRA | -0.035% | -1.6% | 2517 |
| GMCR@2004-01-02 |  | -0.035% | -1.6% | 1068 |
| PRPL@2018-02-05 | PRPL | 0.034% | 1.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1946% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00117 | 145.0% | 0.1701% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1658% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1625% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00107 | 140.1% | 0.1493% | 0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00165 | 87.7% | -0.1448% | -0.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00174 | 83.0% | -0.1444% | -0.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00190 | 72.9% | 0.1386% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1377% | -0.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00197 | 65.2% | -0.1283% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.87 | 1.28 |

## Trials

Trials in this window, every evaluation counted: **3,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
