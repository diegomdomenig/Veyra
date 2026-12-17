# r2_lc59_flow_twin_catchup__w3

Twins' 3-session move orthogonalised on own 3-session move (the peer half only).

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 15% / 1% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 10.7% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.32 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.17 | -0.00 |
| residual Sharpe after momentum and reversal | 0.63 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.32 |
| rank IC x 100 | -0.06 | -0.08 |
| IC t-stat | -0.54 | -0.53 |
| P&L t-stat, gross, unsmoothed | 0.51 | -0.01 |
| Sharpe, gross, best-net half-life | 0.67 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.63** | 0.26 | -0.05 | 0.22 |
| unsmoothed (h0) | 0.17 | 0.33 | 0.03 | -0.13 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.09 | 0.02 | -0.01 | 0.10 | 0.43 | 0.07 | 0.42 | -0.02 | -0.22 | -0.32 | -0.33 | -0.12 | 0.29 | 0.34 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.48 | 0.17 | -9.89% | 10.01% | 79.5% |
| 2 | -2.45 | 0.25 | -5.41% | 5.71% | 45.3% |
| 5 | -1.44 | 0.47 | -3.18% | 3.96% | 31.5% |
| 10 | -0.90 | 0.52 | -2.02% | 2.93% | 23.3% |
| 20 | -0.45 | 0.60 | -1.02% | 2.15% | 17.0% |
| 40 | -0.12 | 0.64 | -0.29% | 1.59% | 12.6% |
| 60 | 0.04 | 0.67 | 0.09% | 1.35% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | -0.09 | 0.08 | 0.05 | 0.14 | 0.29 | 0.10 | 0.18 | 0.06 | -0.00 | -0.07 | 0.08 | 0.14 | 0.18 | -0.05 | -0.18 | -0.36 | -0.17 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.49 | 0.49 | 0.78 | -6.80 | 1.49 | 0.49 |
| 2013 | -0.07 | 0.94 | 0.05 | 0.41 | -8.51 | 0.94 | 0.05 |
| 2014 | -0.30 | 1.48 | 0.60 | 0.30 | -6.76 | 1.48 | 0.60 |
| 2015 | -0.24 | 1.03 | 0.60 | -0.52 | -5.37 | 1.03 | 0.60 |
| 2016 | -0.04 | -0.62 | -1.37 | 0.22 | -4.95 | -0.62 | -1.37 |
| 2017 | 0.50 | -0.19 | -1.00 | 1.14 | -4.94 | -0.19 | -1.00 |
| 2018 | 0.24 | 0.48 | -0.41 | 1.09 | -4.97 | 0.48 | -0.41 |
| 2019 | -0.02 | -0.03 | -0.76 | 0.15 | -4.80 | -0.03 | -0.76 |
| 2020 | -1.08 | 1.69 | 1.31 | -1.60 | -4.32 | 1.69 | 1.31 |
| 2021 | 0.27 | 0.16 | -0.39 | 1.46 | -1.85 | 0.16 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: 14% of the gross P&L (15% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.60% against 1.69%).
- Against the market: long side 0.72% a year (Sharpe 0.42), short side 0.96% (Sharpe 0.65; positive = its names lagged the market); long share 43%. Raw: long 8.56%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.11% | 0.09 | 0.34 |
| mid | 59% | 1.00% | 0.87 | 0.34 |
| high | 35% | 0.58% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYSI@2017-03-09 | BYSI | 0.054% | 3.2% | 24 |
| SDRL@2010-04-15 | SDRL | 0.053% | 3.2% | 1135 |
| GME@2004-01-02 | GME | -0.049% | -2.9% | 2268 |
| PBYI@2012-10-19 | PBYI | 0.046% | 2.7% | 1536 |
| BLNK@2018-02-14 | BLNK | -0.041% | -2.4% | 318 |
| TROX@2012-06-18 | TROX | 0.040% | 2.4% | 1542 |
| SGMO@2004-01-02 | SGMO | -0.040% | -2.4% | 1560 |
| AVAN@2008-04-07 | CLDX | -0.039% | -2.3% | 972 |
| MRNA@2018-12-07 | MRNA | -0.039% | -2.3% | 444 |
| SGRY@2015-10-01 | SGRY | 0.038% | 2.3% | 444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00161 | 295.4% | 0.4752% | 2.8% |  |
| 2021-12-01 | BYSI@2017-03-09 | BYSI | -0.00657 | -61.4% | 0.4033% | 2.4% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00462 | 61.9% | -0.2863% | -1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2348% | -1.4% |  |
| 2020-10-28 | TUP@2004-01-02 | TUP | 0.00655 | 35.1% | 0.2299% | 1.4% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.00663 | -34.6% | -0.2295% | -1.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00301 | -68.8% | 0.2070% | 1.2% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | -0.00889 | -22.9% | 0.2036% | 1.2% |  |
| 2020-05-05 | FLGT@2016-09-29 | FLGT | -0.00826 | -23.5% | 0.1940% | 1.1% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | 0.00289 | 65.2% | 0.1887% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 149% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.34% against 0.37%).
- Against the market: long side 0.23% a year (Sharpe 0.18), short side 0.15% (Sharpe 0.12; positive = its names lagged the market); long share 61%. Raw: long 8.08%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.21% | 0.20 | 0.33 |
| mid | 131% | 0.49% | 0.48 | 0.33 |
| high | -87% | -0.32% | -0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRR@2004-01-02 | CRR | -0.035% | -9.6% | 1721 |
| NVAX@2004-01-02 | NVAX | 0.035% | 9.6% | 683 |
| SA@2004-04-20 | SA | 0.032% | 8.7% | 2374 |
| ITCI@2014-01-31 | ITCI | -0.031% | -8.5% | 1263 |
| CONN@2004-01-02 | CONN | -0.031% | -8.4% | 1955 |
| PLT@2004-01-02 | POLY | -0.030% | -8.1% | 2517 |
| RSC@2004-01-02 | REX | -0.028% | -7.6% | 1600 |
| VAC@2011-11-22 | VAC | 0.028% | 7.5% | 2208 |
| OMER@2009-10-08 | OMER | 0.027% | 7.4% | 1473 |
| BE@2018-07-25 | BE | 0.027% | 7.3% | 507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2578% | -7.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2256% | 6.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00167 | 134.8% | -0.2252% | -6.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00221 | 92.7% | -0.2048% | -5.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00185 | 87.0% | 0.1608% | 4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1581% | 4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00115 | 130.0% | -0.1489% | -4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1246% | 3.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00125 | 92.5% | 0.1158% | 3.1% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00158 | 72.0% | 0.1136% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.06 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
