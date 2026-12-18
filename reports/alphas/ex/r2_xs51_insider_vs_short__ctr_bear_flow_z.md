# r2_xs51_insider_vs_short__ctr_bear_flow_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 40; flow inputs throughout.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 26% / -8% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.93 |
| residual Sharpe after momentum and reversal | 1.18 | 1.07 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.88 |
| rank IC x 100 | 0.35 | 0.02 |
| IC t-stat | 2.86 | 0.22 |
| P&L t-stat, gross, unsmoothed | 2.89 | 2.95 |
| Sharpe, gross, best-net half-life | 0.77 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.36 |
| best-net half-life | 40 | 20 |
| style R² | 0.16 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **1.18** | -0.11 | -0.06 | 0.09 |
| unsmoothed (h0) | 0.93 | 1.18 | -0.11 | -0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.04 | 0.06 | -0.01 | -0.01 | 0.08 | -0.32 | 0.06 | -0.14 | -0.09 | 0.09 | 0.08 | -0.10 | 0.03 | -0.07 | 0.16 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.93 | -0.51% | 1.89% | 15.0% |
| 2 | -0.04 | 0.78 | -0.07% | 1.15% | 9.1% |
| 5 | 0.09 | 0.76 | 0.16% | 0.87% | 6.9% |
| 10 | 0.21 | 0.78 | 0.33% | 0.69% | 5.4% |
| 20 | 0.31 | 0.81 | 0.49% | 0.52% | 4.2% |
| 40 | 0.34 | 0.77 | 0.52% | 0.41% | 3.2% |
| 60 | 0.33 | 0.73 | 0.49% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.34 | 0.34 | 0.32 | 0.35 | 0.30 | 0.29 | 0.32 | 0.32 | 0.34 | 0.37 | 0.40 | 0.44 | 0.38 | 0.39 | 0.39 | 0.37 | 0.41 | 0.45 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.16 | -0.12 | 1.16 | -0.12 | 0.95 | 0.57 |
| 2013 | 0.70 | 1.33 | -0.67 | 1.33 | -0.67 | 0.24 | -0.34 |
| 2014 | 0.82 | 1.11 | -0.45 | 1.11 | -0.45 | -0.51 | -1.02 |
| 2015 | 0.68 | 0.29 | -0.89 | 0.29 | -0.89 | 0.32 | -0.06 |
| 2016 | -0.28 | 0.74 | -0.39 | 0.74 | -0.39 | 1.74 | 1.34 |
| 2017 | 0.12 | 1.99 | 0.62 | 1.99 | 0.62 | 1.14 | 0.69 |
| 2018 | 0.00 | -0.04 | -1.42 | -0.04 | -1.42 | -0.01 | -0.52 |
| 2019 | 0.79 | 3.83 | 2.60 | 3.83 | 2.60 | 2.89 | 2.50 |
| 2020 | 0.09 | 1.42 | 0.59 | 1.42 | 0.59 | 1.46 | 1.05 |
| 2021 | 0.22 | -1.85 | -2.96 | -1.85 | -2.96 | -1.18 | -1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 119% of the gross P&L (26% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.59% against 1.63%).
- Against the market: long side 0.47% a year (Sharpe 0.38), short side 1.16% (Sharpe 0.70; positive = its names lagged the market); long share 29%. Raw: long 8.34%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.20% | 0.91 | 0.30 |
| mid | 17% | 0.27% | 0.19 | 0.31 |
| high | 10% | 0.16% | 0.17 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.093% | 5.7% | 2328 |
| AXK@2004-01-02 | AXDX | 0.087% | 5.4% | 1302 |
| AMC@2013-12-18 | AMC | -0.087% | -5.3% | 1491 |
| FMI@2013-09-25 |  | -0.084% | -5.2% | 862 |
| REXX@2007-07-25 | REXX | -0.075% | -4.6% | 839 |
| ENPH@2012-03-30 | ENPH | -0.069% | -4.2% | 989 |
| FLGT@2016-09-29 | FLGT | -0.059% | -3.6% | 442 |
| KOD@2018-10-04 | KOD | 0.058% | 3.6% | 504 |
| MW@2004-01-02 | TLRD | 0.051% | 3.1% | 1948 |
| GME@2004-01-02 | GME | -0.051% | -3.1% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00434 | 199.7% | 0.8669% | 5.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00387 | 103.9% | -0.4027% | -2.5% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00614 | 58.7% | -0.3599% | -2.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00514 | 67.6% | 0.3477% | 2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00334 | 95.2% | -0.3177% | -2.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00441 | 61.9% | -0.2728% | -1.7% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00561 | -44.1% | -0.2473% | -1.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00506 | -48.4% | 0.2454% | 1.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00449 | 54.5% | -0.2444% | -1.5% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00679 | -35.6% | 0.2418% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.16 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **67,069**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
