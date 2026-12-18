# r2_xs51_insider_vs_short__ctr_bear_flow_k1_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 1, H = 40; flow inputs throughout.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.38 / 1.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 20% / -7% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0031 / -1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.97 |
| residual Sharpe after momentum and reversal | 1.38 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.88 |
| rank IC x 100 | 0.37 | 0.15 |
| IC t-stat | 3.48 | 1.80 |
| P&L t-stat, gross, unsmoothed | 3.22 | 3.14 |
| Sharpe, gross, best-net half-life | 0.72 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.32 |
| best-net half-life | 60 | 20 |
| style R² | 0.31 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **1.38** | -0.14 | -0.04 | 0.19 |
| unsmoothed (h0) | 1.00 | 1.38 | -0.14 | -0.04 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.08 | 0.03 | -0.04 | 0.01 | 0.11 | -0.48 | -0.00 | -0.25 | -0.11 | 0.18 | 0.16 | -0.04 | 0.10 | -0.15 | 0.31 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 1.00 | -0.70% | 1.90% | 15.1% |
| 2 | -0.16 | 0.81 | -0.22% | 1.15% | 9.1% |
| 5 | 0.05 | 0.82 | 0.08% | 0.87% | 6.9% |
| 10 | 0.19 | 0.84 | 0.29% | 0.69% | 5.5% |
| 20 | 0.28 | 0.82 | 0.41% | 0.53% | 4.2% |
| 40 | 0.29 | 0.75 | 0.43% | 0.42% | 3.3% |
| 60 | 0.30 | 0.72 | 0.43% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.38 | 0.43 | 0.40 | 0.39 | 0.37 | 0.36 | 0.34 | 0.33 | 0.36 | 0.37 | 0.37 | 0.39 | 0.40 | 0.34 | 0.36 | 0.33 | 0.36 | 0.39 | 0.38 |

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
| 2018 | -0.02 | 0.89 | -0.67 | 0.89 | -0.67 | 0.86 | 0.36 |
| 2019 | 0.83 | 3.04 | 1.59 | 3.04 | 1.59 | 3.44 | 3.02 |
| 2020 | 0.35 | 0.42 | -0.49 | 0.42 | -0.49 | 0.57 | 0.21 |
| 2021 | -0.04 | -1.01 | -2.44 | -1.01 | -2.44 | -0.74 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 101% of the gross P&L (20% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.36% against 1.46%).
- Against the market: long side 0.58% a year (Sharpe 0.69), short side 0.88% (Sharpe 0.61; positive = its names lagged the market); long share 40%. Raw: long 8.45%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.28% | 1.18 | 0.30 |
| mid | 7% | 0.10% | 0.08 | 0.32 |
| high | 5% | 0.07% | 0.09 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.078% | 5.4% | 2328 |
| FLGT@2016-09-29 | FLGT | -0.063% | -4.3% | 442 |
| AXK@2004-01-02 | AXDX | 0.062% | 4.3% | 1302 |
| CZR@2012-02-08 |  | -0.058% | -4.0% | 1827 |
| FMI@2013-09-25 |  | -0.056% | -3.8% | 862 |
| AMC@2013-12-18 | AMC | -0.054% | -3.7% | 1491 |
| NVDA@2004-01-02 | NVDA | -0.053% | -3.6% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.053% | -3.6% | 819 |
| RRGB@2004-01-02 | RRGB | 0.052% | 3.6% | 2517 |
| PAMT@2012-03-22 | HEAR | 0.048% | 3.3% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00254 | 199.7% | 0.5070% | 3.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00360 | 92.6% | -0.3332% | -2.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00336 | -75.5% | 0.2538% | 1.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00345 | 67.6% | 0.2334% | 1.6% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00323 | -71.0% | 0.2295% | 1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00198 | 103.9% | -0.2059% | -1.4% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00257 | -78.8% | 0.2022% | 1.4% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00339 | 58.7% | -0.1986% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00194 | 95.2% | -0.1852% | -1.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00311 | 57.0% | -0.1775% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.21 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **67,405**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
