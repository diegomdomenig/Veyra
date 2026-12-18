# r2_ma31_homebuilt_surprise_index_cyclical__recpro

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: minus the latest first print of the smoothed recession probability (z-scored over 360 sessions) in place of the index.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.28 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.28 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 12% / -38% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.34.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.11 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.01 | -0.00 |
| residual Sharpe after momentum and reversal | 0.28 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.12 |
| rank IC x 100 | 0.01 | -0.05 |
| IC t-stat | 0.05 | -0.19 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.00 |
| Sharpe, gross, best-net half-life | 0.17 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.12 |
| best-net half-life | 60 | 5 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.23 | **0.28** | 0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.01 | -0.03 | 0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.02 | 0.02 | -0.01 | -0.08 | 0.17 | 0.11 | 0.06 | 0.03 | -0.07 | -0.06 | -0.10 | -0.03 | 0.09 | 0.06 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.01 | -0.90% | 0.72% | 5.7% |
| 2 | -0.59 | -0.07 | -1.12% | 0.78% | 6.2% |
| 5 | -0.35 | 0.15 | -0.65% | 0.72% | 5.7% |
| 10 | -0.26 | 0.23 | -0.47% | 0.70% | 5.5% |
| 20 | -0.36 | 0.07 | -0.67% | 0.60% | 4.8% |
| 40 | -0.18 | 0.16 | -0.32% | 0.41% | 3.3% |
| 60 | -0.13 | 0.17 | -0.24% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.03 | 0.12 | 0.07 | 0.07 | 0.14 | 0.13 | 0.14 | 0.15 | 0.11 | 0.18 | 0.12 | 0.14 | 0.14 | 0.14 | 0.17 | 0.12 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.31 | -0.22 | -1.03 | -0.72 | -1.48 | -0.20 | -0.67 |
| 2015 | 0.27 | 0.59 | 0.16 | 0.42 | -0.08 | 1.61 | 1.26 |
| 2016 | 0.02 | 0.60 | 0.02 | 0.04 | -0.45 | 0.82 | 0.40 |
| 2017 | -0.15 | -1.32 | -1.88 | -0.45 | -1.03 | -1.17 | -1.46 |
| 2018 | -0.35 | -1.28 | -2.02 | -0.31 | -1.01 | -1.04 | -1.39 |
| 2019 | 0.44 | 2.14 | 1.52 | 0.75 | 0.14 | 0.28 | -0.08 |
| 2020 | -0.02 | 0.36 | -0.09 | -0.49 | -0.98 | 0.65 | 0.40 |
| 2021 | 0.12 | 0.14 | -0.37 | 0.37 | -0.17 | -0.54 | -0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.23

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.50% against 0.43%).
- Against the market: long side 0.61% a year (Sharpe 0.53), short side -0.17% (Sharpe -0.15; positive = its names lagged the market); long share 140%. Raw: long 6.07%, short -5.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.02 | 0.25 |
| mid | 25% | 0.11% | 0.11 | 0.26 |
| high | 71% | 0.30% | 0.30 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BETR@2015-08-05 |  | -0.044% | -10.4% | 40 |
| PBF@2012-12-13 | PBF | -0.042% | -9.7% | 1658 |
| SM@2004-01-02 | SM | -0.033% | -7.8% | 1777 |
| DBRN@2004-01-02 | ASNA | -0.033% | -7.6% | 728 |
| PTCT@2013-06-20 | PTCT | -0.030% | -7.0% | 1509 |
| ENDP@2004-01-02 | ENDP | -0.028% | -6.5% | 1418 |
| ENPH@2012-03-30 | ENPH | 0.025% | 5.9% | 758 |
| Z@2011-07-20 | Z | -0.025% | -5.8% | 1987 |
| WLL@2004-01-02 | WLL | 0.025% | 5.8% | 1547 |
| ANGI@2011-11-17 | ANGI | 0.024% | 5.6% | 1718 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00448 | 71.6% | -0.3208% | -7.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2239% | -5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00130 | 121.7% | 0.1578% | 3.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00113 | 124.5% | 0.1406% | 3.3% |  |
| 2016-12-02 | DBRN@2004-01-02 | ASNA | -0.00654 | 20.2% | -0.1324% | -3.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00155 | -84.5% | 0.1310% | 3.1% | yes |
| 2020-04-09 | MCFT@2015-07-17 | MCFT | -0.00405 | 31.8% | -0.1286% | -3.0% |  |
| 2020-02-11 | DMN@2004-01-02 | PYX | 0.00417 | -30.0% | -0.1250% | -2.9% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00226 | 53.7% | 0.1214% | 2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00136 | 88.3% | -0.1203% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 623% of the gross P&L (11% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.02%).
- Against the market: long side 0.42% a year (Sharpe 0.36), short side -0.39% (Sharpe -0.35; positive = its names lagged the market); long share 1527%. Raw: long 5.88%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -264% | -0.05% | -0.06 | 0.25 |
| mid | 43% | 0.01% | 0.01 | 0.26 |
| high | 321% | 0.07% | 0.06 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | -0.044% | -211.6% | 1658 |
| PTCT@2013-06-20 | PTCT | -0.043% | -208.6% | 1509 |
| OMI@2004-01-02 | OMI | 0.030% | 145.6% | 1837 |
| BAS@2005-12-09 | BAS | 0.029% | 139.2% | 853 |
| LXU@2004-01-02 | LXU | 0.026% | 124.0% | 1062 |
| WTW@2004-01-02 | WW | -0.025% | -122.9% | 1881 |
| SM@2004-01-02 | SM | -0.024% | -115.4% | 1777 |
| PRTA@2012-12-21 | PRTA | 0.023% | 111.5% | 1593 |
| FRED@2004-01-02 | FRED | 0.023% | 111.2% | 939 |
| KSS@2004-01-02 | KSS | 0.023% | 110.9% | 1987 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2189% | -106.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | 78.6% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00126 | 121.7% | 0.1528% | 74.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 68.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 60.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | 59.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00131 | 88.3% | -0.1155% | -55.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | -55.4% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -53.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00120 | 91.1% | -0.1096% | -53.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.03 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **71,255**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
