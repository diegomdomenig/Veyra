# r2_xs51_insider_vs_short__ctr_iabs_z

Control: as __ctr_bear_z without the short condition: minus 1[IABS >= 2]; Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 148% / 21% / -15% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.74 |
| residual Sharpe after momentum and reversal | 1.08 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.70 |
| rank IC x 100 | 0.28 | 0.04 |
| IC t-stat | 2.60 | 0.51 |
| P&L t-stat, gross, unsmoothed | 2.11 | 2.34 |
| Sharpe, gross, best-net half-life | 0.63 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.30 |
| best-net half-life | 40 | 20 |
| style R² | 0.32 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **1.08** | -0.17 | -0.05 | 0.24 |
| unsmoothed (h0) | 0.67 | 1.08 | -0.17 | -0.05 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.10 | -0.01 | 0.01 | 0.01 | 0.08 | -0.51 | 0.04 | -0.25 | -0.13 | 0.20 | 0.19 | 0.01 | 0.12 | -0.16 | 0.32 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.67 | -0.30% | 1.13% | 9.0% |
| 2 | -0.06 | 0.58 | -0.09% | 0.78% | 6.2% |
| 5 | 0.03 | 0.59 | 0.04% | 0.64% | 5.1% |
| 10 | 0.11 | 0.62 | 0.17% | 0.54% | 4.3% |
| 20 | 0.20 | 0.65 | 0.31% | 0.44% | 3.5% |
| 40 | 0.23 | 0.63 | 0.34% | 0.36% | 2.9% |
| 60 | 0.22 | 0.61 | 0.33% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.28 | 0.27 | 0.28 | 0.26 | 0.25 | 0.27 | 0.27 | 0.29 | 0.31 | 0.34 | 0.34 | 0.32 | 0.35 | 0.34 | 0.32 | 0.34 | 0.35 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.45 | 0.45 | 1.45 | 0.45 | 0.75 | 0.32 |
| 2013 | 0.73 | 1.67 | 0.44 | 1.67 | 0.44 | 0.92 | 0.36 |
| 2014 | 0.52 | 0.31 | -0.82 | 0.31 | -0.82 | 0.02 | -0.46 |
| 2015 | 0.53 | 0.03 | -0.84 | 0.03 | -0.84 | -0.11 | -0.47 |
| 2016 | -0.32 | 0.78 | -0.07 | 0.78 | -0.07 | 1.48 | 1.11 |
| 2017 | 0.12 | 1.14 | 0.21 | 1.14 | 0.21 | 0.34 | -0.06 |
| 2018 | -0.08 | -0.60 | -1.64 | -0.60 | -1.64 | -0.04 | -0.51 |
| 2019 | 0.73 | 2.33 | 1.34 | 2.33 | 1.34 | 2.79 | 2.37 |
| 2020 | 0.30 | 1.01 | 0.47 | 1.01 | 0.47 | 1.24 | 0.88 |
| 2021 | -0.16 | -1.01 | -1.80 | -1.01 | -1.80 | -1.03 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 148% of the gross P&L (21% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.07% against 1.08%).
- Against the market: long side 0.38% a year (Sharpe 0.41), short side 0.71% (Sharpe 0.44; positive = its names lagged the market); long share 35%. Raw: long 8.25%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 1.01% | 0.87 | 0.30 |
| mid | 8% | 0.08% | 0.07 | 0.32 |
| high | -1% | -0.01% | -0.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -7.7% | 2285 |
| RUN@2015-08-05 | RUN | -0.078% | -7.2% | 1300 |
| AXK@2004-01-02 | AXDX | 0.070% | 6.5% | 1302 |
| AVII@2004-01-02 | SRPT | 0.064% | 6.0% | 2328 |
| DXCM@2005-04-14 | DXCM | -0.064% | -5.9% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.063% | -5.9% | 944 |
| FMI@2013-09-25 |  | -0.063% | -5.8% | 862 |
| SGMS@2004-01-02 | SGMS | 0.055% | 5.1% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.052% | -4.9% | 442 |
| RRGB@2004-01-02 | RRGB | 0.052% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00265 | 199.7% | 0.5303% | 4.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00267 | 134.8% | -0.3598% | -3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00247 | 103.9% | -0.2570% | -2.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00378 | 67.6% | 0.2558% | 2.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00265 | 92.7% | -0.2461% | -2.3% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00414 | 58.7% | -0.2426% | -2.3% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00384 | 59.0% | -0.2266% | -2.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00319 | 61.9% | -0.1974% | -1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00303 | -64.1% | 0.1942% | 1.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00317 | 58.6% | 0.1858% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.10 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **66,901**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
