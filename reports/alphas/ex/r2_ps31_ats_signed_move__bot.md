# r2_ps31_ats_signed_move__bot

PS31 main within the less liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 14% / 12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.17 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -2.81 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 11.2% |
| cost-model cost a year | 5.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.58 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.60 | 0.43 |
| residual Sharpe after momentum and reversal | 0.64 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.40 |
| rank IC x 100 | 0.02 | -0.01 |
| IC t-stat | 0.38 | -0.20 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.39 |
| Sharpe, gross, best-net half-life | 0.46 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.61 | **0.64** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.60 | 0.61 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | 0.19 | 0.03 | -0.08 | 0.06 | 0.24 | -0.01 | 0.08 | 0.10 | -0.12 | -0.07 | -0.17 | -0.06 | 0.10 | 0.12 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.20 | 0.60 | -10.00% | 10.71% | 85.0% |
| 2 | -3.17 | 0.61 | -5.37% | 6.16% | 48.9% |
| 5 | -2.16 | 0.48 | -3.70% | 4.27% | 33.9% |
| 10 | -1.66 | 0.34 | -2.80% | 3.13% | 24.8% |
| 20 | -1.22 | 0.29 | -2.03% | 2.27% | 18.0% |
| 40 | -0.74 | 0.38 | -1.27% | 1.66% | 13.2% |
| 60 | -0.47 | 0.46 | -0.84% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | -0.00 | 0.02 | -0.03 | 0.02 | -0.02 | -0.04 | -0.02 | -0.06 | -0.08 | -0.13 | -0.05 | -0.08 | -0.04 | -0.00 | 0.03 | 0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.23 | -4.61 | -0.13 | -9.22 | -0.34 | -1.41 |
| 2013 | 0.13 | 1.32 | -3.79 | 2.12 | -6.52 | 1.09 | -0.04 |
| 2014 | -0.05 | 1.10 | -3.34 | 0.20 | -7.96 | 0.69 | -0.33 |
| 2015 | -0.20 | 0.76 | -3.19 | -0.11 | -7.61 | -0.56 | -1.54 |
| 2016 | 0.05 | 1.31 | -2.55 | 1.32 | -5.10 | 1.70 | 0.76 |
| 2017 | 0.01 | 0.51 | -3.97 | 1.30 | -6.47 | 0.12 | -0.90 |
| 2018 | 0.19 | 0.45 | -3.76 | 0.78 | -6.47 | 0.80 | -0.13 |
| 2019 | 0.05 | -0.52 | -4.52 | 0.39 | -6.93 | -0.20 | -1.11 |
| 2020 | -0.03 | 0.06 | -2.30 | 0.14 | -4.16 | -0.45 | -1.28 |
| 2021 | -0.02 | 1.48 | -2.03 | 0.45 | -5.98 | 1.61 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.61

- Top 1% of name-days: 86% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.68% against 1.04%).
- Against the market: long side 0.62% a year (Sharpe 0.32), short side 0.42% (Sharpe 0.23; positive = its names lagged the market); long share 60%. Raw: long 8.50%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.68% | 0.47 | 0.67 |
| mid | 35% | 0.37% | 0.38 | 0.33 |
| high | -1% | -0.01% | -0.48 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.066% | 6.3% | 1760 |
| FLXN@2014-02-12 |  | 0.054% | 5.2% | 1235 |
| AXL@2004-01-02 | AXL | 0.050% | 4.8% | 2075 |
| VRTV@2014-07-02 | VRTV | -0.050% | -4.8% | 940 |
| CVM@2004-01-02 | CVM | -0.048% | -4.6% | 586 |
| XONE@2013-02-07 |  | 0.047% | 4.6% | 1124 |
| OMER@2009-10-08 | OMER | 0.046% | 4.4% | 1740 |
| PARR@2014-07-22 | PARR | 0.043% | 4.2% | 586 |
| NBIX@2004-01-02 | NBIX | -0.043% | -4.1% | 1004 |
| FRGIV@2012-04-26 | FRGI | -0.042% | -4.0% | 1698 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00319 | 146.0% | 0.4660% | 4.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00290 | 109.7% | 0.3184% | 3.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00283 | 112.4% | 0.3178% | 3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00094 | 281.1% | 0.2629% | 2.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00289 | 89.7% | -0.2590% | -2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00270 | 95.1% | 0.2563% | 2.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00247 | -87.3% | 0.2158% | 2.1% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 130.4% | 0.2069% | 2.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00254 | 81.1% | 0.2059% | 2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00157 | 121.7% | -0.1910% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.67% against 0.96%).
- Against the market: long side 0.59% a year (Sharpe 0.31), short side 0.37% (Sharpe 0.20; positive = its names lagged the market); long share 62%. Raw: long 8.48%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.32% | 0.23 | 0.68 |
| mid | 67% | 0.65% | 0.68 | 0.32 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.074% | -7.7% | 1394 |
| ESPR@2013-06-26 | ESPR | 0.060% | 6.2% | 1162 |
| ICPT@2012-10-11 | ICPT | 0.050% | 5.2% | 296 |
| RETA@2016-05-26 | RETA | 0.050% | 5.2% | 403 |
| HTI@2004-11-01 | HALO | 0.050% | 5.2% | 2231 |
| FLXN@2014-02-12 |  | 0.047% | 4.9% | 1169 |
| FRGIV@2012-04-26 | FRGI | -0.043% | -4.5% | 1698 |
| XENT@2014-07-24 | XENT | 0.042% | 4.4% | 1614 |
| RTRX@2014-01-10 | TVTX | 0.041% | 4.2% | 1658 |
| SKYW@2004-01-02 | SKYW | -0.038% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00153 | 281.1% | 0.4313% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00183 | 230.9% | 0.4237% | 4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00201 | 193.5% | -0.3886% | -4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00233 | 146.0% | 0.3401% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00172 | 172.2% | 0.2970% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00155 | 168.1% | -0.2612% | -2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00258 | -87.3% | 0.2255% | 2.3% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00259 | 83.0% | -0.2146% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00155 | 130.4% | 0.2023% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00174 | 112.4% | 0.1952% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.03 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **26,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
