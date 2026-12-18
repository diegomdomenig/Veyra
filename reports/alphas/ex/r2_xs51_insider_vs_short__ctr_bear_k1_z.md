# r2_xs51_insider_vs_short__ctr_bear_k1_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 1, H = 40; position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 21% / -20% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0030 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.79 |
| residual Sharpe after momentum and reversal | 1.14 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.71 |
| rank IC x 100 | 0.41 | 0.20 |
| IC t-stat | 3.76 | 2.36 |
| P&L t-stat, gross, unsmoothed | 2.53 | 2.49 |
| Sharpe, gross, best-net half-life | 0.66 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **1.14** | -0.14 | -0.04 | 0.17 |
| unsmoothed (h0) | 0.80 | 1.14 | -0.14 | -0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.09 | 0.01 | 0.00 | -0.01 | 0.06 | -0.48 | -0.01 | -0.23 | -0.12 | 0.16 | 0.16 | -0.04 | 0.11 | -0.14 | 0.29 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.80 | -0.90% | 1.87% | 14.8% |
| 2 | -0.32 | 0.66 | -0.47% | 1.21% | 9.6% |
| 5 | -0.13 | 0.67 | -0.19% | 0.93% | 7.3% |
| 10 | 0.00 | 0.67 | 0.01% | 0.72% | 5.7% |
| 20 | 0.12 | 0.67 | 0.17% | 0.55% | 4.3% |
| 40 | 0.20 | 0.66 | 0.29% | 0.43% | 3.4% |
| 60 | 0.24 | 0.66 | 0.35% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.43 | 0.51 | 0.48 | 0.49 | 0.44 | 0.45 | 0.43 | 0.43 | 0.44 | 0.42 | 0.39 | 0.41 | 0.43 | 0.34 | 0.35 | 0.32 | 0.36 | 0.37 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.68 | -0.04 | 1.68 | -0.04 | 0.90 | 0.47 |
| 2013 | 0.81 | 1.56 | -0.85 | 1.56 | -0.85 | 0.53 | -0.07 |
| 2014 | 0.66 | 1.72 | -0.20 | 1.72 | -0.20 | -0.17 | -0.73 |
| 2015 | 0.70 | -0.55 | -2.00 | -0.55 | -2.00 | -0.62 | -1.00 |
| 2016 | -0.23 | 0.83 | -0.78 | 0.83 | -0.78 | 1.99 | 1.56 |
| 2017 | 0.26 | 2.81 | 1.15 | 2.81 | 1.15 | 0.76 | 0.30 |
| 2018 | 0.13 | 1.23 | -0.32 | 1.23 | -0.32 | 0.94 | 0.43 |
| 2019 | 0.81 | 2.61 | 1.25 | 2.61 | 1.25 | 3.41 | 2.99 |
| 2020 | 0.49 | -0.07 | -0.87 | -0.07 | -0.87 | 0.37 | 0.01 |
| 2021 | 0.15 | -1.52 | -2.69 | -1.52 | -2.69 | -1.05 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 75% of the gross P&L (21% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.12% against 1.21%).
- Against the market: long side 0.65% a year (Sharpe 0.76), short side 0.57% (Sharpe 0.38; positive = its names lagged the market); long share 53%. Raw: long 8.52%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 1.39% | 1.26 | 0.30 |
| mid | -14% | -0.17% | -0.15 | 0.32 |
| high | -1% | -0.01% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.081% | -6.7% | 944 |
| AVII@2004-01-02 | SRPT | 0.072% | 6.0% | 2328 |
| GME@2004-01-02 | GME | -0.065% | -5.3% | 2285 |
| AXK@2004-01-02 | AXDX | 0.062% | 5.1% | 1302 |
| CZR@2012-02-08 |  | -0.060% | -5.0% | 1827 |
| FLGT@2016-09-29 | FLGT | -0.058% | -4.8% | 442 |
| NVTA@2015-02-12 | NVTA | -0.057% | -4.7% | 819 |
| AMC@2013-12-18 | AMC | -0.053% | -4.4% | 1491 |
| RRGB@2004-01-02 | RRGB | 0.052% | 4.3% | 2517 |
| FMI@2013-09-25 |  | -0.051% | -4.2% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00254 | 199.7% | 0.5070% | 4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00258 | 134.8% | -0.3473% | -2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00259 | 92.7% | -0.2402% | -2.0% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00325 | -73.9% | 0.2401% | 2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00245 | 95.2% | -0.2335% | -1.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00345 | 67.6% | 0.2334% | 1.9% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00323 | -71.0% | 0.2295% | 1.9% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00257 | -78.8% | 0.2022% | 1.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00312 | -64.1% | 0.2002% | 1.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00347 | 57.0% | -0.1980% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.23 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **67,041**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
