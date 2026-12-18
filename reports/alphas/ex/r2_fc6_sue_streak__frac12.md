# r2_fc6_sue_streak__frac12

Track record over 12 quarters: share with a positive seasonal EPS surprise (public by the release, at least 9), minus 0.5; held 60 sessions.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 2.56 |
| IC t-stat (Newey-West, 10 lags) | 7.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | 0.0070 / 7.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.68 | 0.33 |
| residual Sharpe after momentum and reversal | 0.57 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.55 |
| rank IC x 100 | 0.64 | 0.83 |
| IC t-stat | 7.53 | 7.15 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.02 |
| Sharpe, gross, best-net half-life | 0.69 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.57** | 0.08 | 0.02 | 0.07 |
| unsmoothed (h0) | 0.68 | 0.51 | 0.11 | 0.03 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | -0.07 | 0.08 | -0.03 | -0.01 | 0.25 | -0.06 | 0.33 | 0.04 | -0.13 | -0.20 | 0.16 | -0.13 | 0.15 | 0.25 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.68 | -0.17% | 0.86% | 6.8% |
| 2 | -0.08 | 0.46 | -0.11% | 0.50% | 4.0% |
| 5 | 0.03 | 0.48 | 0.03% | 0.36% | 2.9% |
| 10 | 0.20 | 0.59 | 0.27% | 0.28% | 2.3% |
| 20 | 0.23 | 0.62 | 0.31% | 0.26% | 2.1% |
| 40 | 0.27 | 0.65 | 0.35% | 0.26% | 2.1% |
| 60 | 0.30 | 0.69 | 0.40% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.62 | 0.61 | 0.57 | 0.56 | 0.55 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.55 | 0.55 | 0.54 | 0.54 | 0.52 | 0.52 | 0.51 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 0.51 | 0.11 | 1.16 | 0.28 | 0.51 | 0.11 |
| 2013 | 0.55 | 1.07 | 0.54 | -0.09 | -1.24 | 1.07 | 0.54 |
| 2014 | 0.28 | -0.05 | -0.47 | -0.82 | -1.82 | -0.05 | -0.47 |
| 2015 | 0.96 | 2.24 | 1.79 | 2.32 | 1.40 | 2.24 | 1.79 |
| 2016 | 0.32 | -0.48 | -0.89 | 0.20 | -0.62 | -0.48 | -0.89 |
| 2017 | 1.15 | 1.63 | 1.23 | 1.87 | 0.95 | 1.63 | 1.23 |
| 2018 | 0.55 | 1.07 | 0.72 | 1.10 | 0.27 | 1.07 | 0.72 |
| 2019 | 0.54 | 0.44 | 0.06 | 0.42 | -0.44 | 0.44 | 0.06 |
| 2020 | 0.04 | -0.33 | -0.69 | -0.75 | -1.34 | -0.33 | -0.69 |
| 2021 | 1.01 | 1.33 | 1.02 | 1.77 | 1.15 | 1.33 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.00% against 0.91%).
- Against the market: long side 0.82% a year (Sharpe 0.80), short side 0.09% (Sharpe 0.09; positive = its names lagged the market); long share 90%. Raw: long 8.69%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.35% | 0.47 | 0.29 |
| mid | 47% | 0.43% | 0.52 | 0.32 |
| high | 14% | 0.12% | 0.15 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.069% | -7.6% | 2517 |
| GME@2004-01-02 | GME | -0.060% | -6.6% | 2214 |
| NVAX@2004-01-02 | NVAX | 0.056% | 6.2% | 973 |
| NFLX@2004-01-02 | NFLX | 0.050% | 5.6% | 2512 |
| CRM@2004-06-23 | CRM | -0.048% | -5.3% | 2517 |
| GMCR@2004-01-02 |  | 0.041% | 4.5% | 920 |
| MTD@2004-01-02 | MTD | 0.036% | 3.9% | 2373 |
| W@2014-10-02 | W | -0.036% | -3.9% | 1295 |
| ATKR@2016-06-10 | ATKR | 0.036% | 3.9% | 983 |
| BOOT@2014-10-30 | BOOT | 0.035% | 3.9% | 1303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1700% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1419% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1391% | 1.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00136 | 101.1% | 0.1378% | 1.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00149 | 87.3% | 0.1297% | 1.4% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00581 | 22.1% | 0.1283% | 1.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00138 | 92.4% | 0.1273% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1270% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1182% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1161% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: -68% of the gross P&L (12% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.07% against 0.94%).
- Against the market: long side 0.86% a year (Sharpe 0.79), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 92%. Raw: long 8.74%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.39% | 0.52 | 0.29 |
| mid | 32% | 0.30% | 0.37 | 0.32 |
| high | 27% | 0.25% | 0.29 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -7.3% | 1858 |
| BAC@2004-01-02 | BAC | -0.067% | -7.2% | 2378 |
| W@2014-10-02 | W | -0.048% | -5.1% | 1182 |
| NVAX@2004-01-02 | NVAX | 0.048% | 5.0% | 882 |
| NFLX@2004-01-02 | NFLX | 0.044% | 4.6% | 2364 |
| MU@2004-01-02 | MU | -0.041% | -4.3% | 2201 |
| CRM@2004-06-23 | CRM | -0.040% | -4.3% | 2363 |
| CROX@2006-02-08 | CROX | 0.040% | 4.2% | 1915 |
| CREE@2004-01-02 | WOLF | -0.038% | -4.0% | 2088 |
| MSTR@2004-01-02 | MSTR | -0.036% | -3.8% | 2081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1908% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00125 | 130.0% | 0.1620% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1605% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1562% | -1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00126 | 120.1% | -0.1508% | -1.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00136 | 101.1% | 0.1372% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1357% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00077 | 170.8% | -0.1315% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00124 | 103.9% | -0.1290% | -1.4% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00676 | 18.8% | -0.1270% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.70 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **30,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
