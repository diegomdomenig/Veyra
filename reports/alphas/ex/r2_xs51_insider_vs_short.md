# r2_xs51_insider_vs_short

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; score rk(INET) (1 + 2 max(SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] (1 + max(SHT, 0)); position inputs where at least half the universe has u (2018 on), flow inputs before (catalogue (a)).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.56 |
| residual Sharpe after momentum and reversal | 1.01 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.55 |
| rank IC x 100 | 0.09 | -0.07 |
| IC t-stat | 1.52 | -0.87 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.70 |
| Sharpe, gross, best-net half-life | 0.28 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.13 |
| best-net half-life | 10 | 0 |
| style R² | 0.58 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **1.01** | -0.26 | 0.04 | 0.53 |
| unsmoothed (h0) | 0.50 | 1.01 | -0.26 | 0.04 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.20 | -0.11 | -0.07 | 0.05 | 0.09 | -0.69 | -0.13 | -0.34 | -0.18 | 0.34 | 0.35 | 0.26 | 0.29 | -0.25 | 0.58 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.50 | -0.29% | 0.85% | 6.7% |
| 2 | -0.15 | 0.36 | -0.25% | 0.61% | 4.8% |
| 5 | -0.12 | 0.32 | -0.21% | 0.52% | 4.1% |
| 10 | -0.12 | 0.28 | -0.21% | 0.46% | 3.7% |
| 20 | -0.14 | 0.22 | -0.25% | 0.40% | 3.2% |
| 40 | -0.16 | 0.16 | -0.29% | 0.34% | 2.7% |
| 60 | -0.18 | 0.12 | -0.34% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.06 | 0.06 | 0.08 | 0.06 | 0.07 | 0.07 | 0.07 | 0.06 | 0.07 | 0.07 | 0.09 | 0.09 | 0.07 | 0.07 | 0.07 | 0.07 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.94 | -0.01 | 0.94 | -0.01 | 0.49 | -0.07 |
| 2013 | 0.35 | 2.16 | 0.98 | 2.16 | 0.98 | 2.13 | 1.45 |
| 2014 | 0.10 | -0.34 | -1.41 | -0.34 | -1.41 | -0.60 | -1.27 |
| 2015 | -0.08 | -0.57 | -1.19 | -0.57 | -1.19 | -0.76 | -1.14 |
| 2016 | 0.22 | 1.92 | 1.21 | 1.92 | 1.21 | 1.97 | 1.54 |
| 2017 | -0.17 | 1.05 | 0.21 | 1.05 | 0.21 | 0.55 | 0.04 |
| 2018 | -0.14 | 0.28 | -0.50 | 0.28 | -0.50 | 0.22 | -0.26 |
| 2019 | 0.70 | 2.10 | 1.48 | 2.10 | 1.48 | 1.57 | 1.21 |
| 2020 | 0.00 | -0.66 | -1.07 | -0.66 | -1.07 | -0.77 | -1.03 |
| 2021 | -0.23 | -0.04 | -0.68 | -0.04 | -0.68 | -0.28 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 138% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.87% against 0.81%).
- Against the market: long side 0.44% a year (Sharpe 0.44), short side 0.37% (Sharpe 0.36; positive = its names lagged the market); long share 54%. Raw: long 8.31%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 0.80% | 1.09 | 0.32 |
| mid | 7% | 0.05% | 0.06 | 0.33 |
| high | -6% | -0.04% | -0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -7.2% | 2285 |
| OSTK@2004-01-02 | OSTK | 0.045% | 5.6% | 2181 |
| OIS@2004-01-02 | OIS | 0.041% | 5.1% | 2075 |
| CDIS@2004-01-02 | HLX | 0.038% | 4.7% | 1968 |
| SAM@2004-01-02 | SAM | -0.038% | -4.7% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.037% | -4.6% | 442 |
| NVTA@2015-02-12 | NVTA | -0.036% | -4.4% | 819 |
| VRX@2004-01-02 | BHC | 0.034% | 4.1% | 2517 |
| CVM@2004-01-02 | CVM | 0.031% | 3.8% | 588 |
| FMI@2013-09-25 |  | -0.031% | -3.8% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00155 | 134.8% | -0.2091% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00156 | 92.7% | -0.1444% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1309% | -1.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00148 | 86.9% | -0.1289% | -1.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00133 | 92.6% | -0.1227% | -1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00129 | 95.1% | 0.1223% | 1.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00139 | -78.8% | 0.1092% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1074% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00121 | 87.7% | 0.1062% | 1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00117 | -87.3% | 0.1023% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.04 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **65,879**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
