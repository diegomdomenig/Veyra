# r2_pr3_ivol_term_structure__rise

Main score, only where the 21-session residual return is positive.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.31 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.36 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.51 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.51 |
| residual Sharpe after momentum and reversal | 0.31 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.52 |
| rank IC x 100 | 0.31 | 0.41 |
| IC t-stat | 3.38 | 4.58 |
| P&L t-stat, gross, unsmoothed | 0.93 | 1.54 |
| Sharpe, gross, best-net half-life | 0.10 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.40 |
| best-net half-life | 40 | 20 |
| style R² | 0.42 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.45 | **0.31** | 0.08 | 0.04 | 0.06 |
| unsmoothed (h0) | 0.34 | 0.17 | 0.07 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.38 | -0.09 | -0.01 | 0.36 | 0.33 | -0.06 | 0.23 | -0.19 | -0.30 | -0.29 | -0.31 | -0.32 | 0.29 | 0.42 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.34 | 0.34 | -4.25% | 4.62% | 36.7% |
| 2 | -1.04 | 0.35 | -1.79% | 2.13% | 16.9% |
| 5 | -0.59 | 0.45 | -0.98% | 1.47% | 11.7% |
| 10 | -0.52 | 0.26 | -0.89% | 1.07% | 8.5% |
| 20 | -0.30 | 0.19 | -0.54% | 0.63% | 5.0% |
| 40 | -0.28 | 0.10 | -0.51% | 0.43% | 3.4% |
| 60 | -0.31 | 0.04 | -0.57% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.23 | 0.26 | 0.25 | 0.19 | 0.15 | 0.18 | 0.15 | 0.14 | 0.13 | 0.07 | 0.10 | 0.09 | 0.09 | 0.09 | 0.06 | 0.07 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.02 | -1.50 | -0.09 | -3.80 | -0.93 | -1.52 |
| 2013 | 0.00 | -0.65 | -2.26 | -1.76 | -5.59 | -0.79 | -1.36 |
| 2014 | 0.31 | 0.74 | -0.69 | 0.37 | -3.03 | 0.23 | -0.33 |
| 2015 | 0.37 | 0.61 | -0.56 | 0.56 | -2.48 | 1.23 | 0.87 |
| 2016 | 0.43 | -0.42 | -1.60 | -0.42 | -3.61 | -1.32 | -1.67 |
| 2017 | 0.27 | -0.48 | -1.89 | 0.26 | -3.33 | -0.60 | -1.14 |
| 2018 | 0.37 | 1.09 | -0.22 | 0.40 | -3.16 | 1.23 | 0.78 |
| 2019 | 0.24 | -0.25 | -1.57 | 0.06 | -2.81 | -0.58 | -1.10 |
| 2020 | 1.07 | 2.47 | 1.88 | 2.29 | 0.73 | 1.58 | 1.35 |
| 2021 | -0.18 | -0.58 | -1.40 | -0.49 | -2.70 | -0.88 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.45

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.58% against 0.75%).
- Against the market: long side 0.54% a year (Sharpe 0.42), short side 0.26% (Sharpe 0.22; positive = its names lagged the market); long share 67%. Raw: long 8.37%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.14% | 0.14 | 0.33 |
| mid | 38% | 0.29% | 0.30 | 0.33 |
| high | 43% | 0.32% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.076% | 10.2% | 813 |
| ENPH@2012-03-30 | ENPH | 0.053% | 7.0% | 630 |
| OSTK@2004-01-02 | OSTK | -0.050% | -6.8% | 1452 |
| MGNX@2013-10-10 | MGNX | -0.046% | -6.2% | 953 |
| GME@2004-01-02 | GME | -0.046% | -6.2% | 1722 |
| OMI@2004-01-02 | OMI | 0.044% | 5.9% | 1812 |
| STRP@2013-08-01 |  | 0.042% | 5.7% | 229 |
| ECYT@2011-02-04 |  | 0.037% | 4.9% | 573 |
| GEB@2004-01-02 | INO | 0.036% | 4.8% | 821 |
| DXCM@2005-04-14 | DXCM | 0.035% | 4.7% | 1967 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00213 | 151.2% | 0.3220% | 4.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00196 | 145.0% | 0.2840% | 3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00149 | 172.2% | -0.2564% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2555% | -3.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00201 | 98.0% | 0.1970% | 2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00150 | 121.7% | -0.1824% | -2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00159 | 112.4% | 0.1783% | 2.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00197 | -84.5% | 0.1663% | 2.2% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00233 | 64.9% | 0.1510% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1504% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -33% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.59% against 0.62%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.62% (Sharpe 0.32; positive = its names lagged the market); long share 5%. Raw: long 7.87%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.06% | 0.05 | 0.32 |
| mid | 58% | 0.35% | 0.33 | 0.33 |
| high | 32% | 0.20% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.097% | 15.7% | 588 |
| MGNX@2013-10-10 | MGNX | -0.080% | -13.0% | 598 |
| NVDA@2004-01-02 | NVDA | 0.056% | 9.1% | 1542 |
| ENPH@2012-03-30 | ENPH | 0.052% | 8.4% | 490 |
| OSTK@2004-01-02 | OSTK | -0.051% | -8.4% | 989 |
| PTCT@2013-06-20 | PTCT | 0.049% | 8.0% | 984 |
| QDEL@2004-01-02 | QDEL | -0.046% | -7.5% | 1444 |
| LSCC@2004-01-02 | LSCC | 0.046% | 7.5% | 1008 |
| CWEI@2004-01-02 |  | -0.040% | -6.4% | 716 |
| RUBI@2014-04-02 | MGNI | -0.039% | -6.4% | 269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00295 | 230.9% | -0.6811% | -11.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00218 | 172.2% | -0.3754% | -6.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00237 | 151.2% | 0.3590% | 5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00169 | 193.5% | -0.3265% | -5.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00486 | 64.9% | 0.3155% | 5.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00300 | 98.0% | 0.2937% | 4.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00311 | 81.4% | 0.2532% | 4.1% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00374 | -64.7% | -0.2418% | -3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00211 | 112.4% | 0.2375% | 3.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00253 | -84.5% | 0.2136% | 3.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.42 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **6,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
