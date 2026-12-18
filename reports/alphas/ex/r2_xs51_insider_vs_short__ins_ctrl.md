# r2_xs51_insider_vs_short__ins_ctrl

Control: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; rk(INET) alone (the insider base, no short information).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 148% / 14% / -12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.53 |
| residual Sharpe after momentum and reversal | 0.94 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.52 |
| rank IC x 100 | 0.08 | -0.07 |
| IC t-stat | 1.28 | -0.81 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.61 |
| Sharpe, gross, best-net half-life | 0.24 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.10 |
| best-net half-life | 10 | 0 |
| style R² | 0.58 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.94** | -0.26 | 0.04 | 0.54 |
| unsmoothed (h0) | 0.44 | 0.94 | -0.26 | 0.04 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.20 | -0.12 | -0.07 | 0.06 | 0.08 | -0.69 | -0.14 | -0.34 | -0.18 | 0.34 | 0.35 | 0.26 | 0.30 | -0.25 | 0.58 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.44 | -0.36% | 0.83% | 6.6% |
| 2 | -0.20 | 0.30 | -0.35% | 0.60% | 4.8% |
| 5 | -0.17 | 0.27 | -0.30% | 0.52% | 4.1% |
| 10 | -0.16 | 0.24 | -0.28% | 0.46% | 3.6% |
| 20 | -0.16 | 0.19 | -0.30% | 0.40% | 3.2% |
| 40 | -0.18 | 0.14 | -0.33% | 0.34% | 2.7% |
| 60 | -0.20 | 0.10 | -0.38% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | 0.05 | 0.05 | 0.07 | 0.05 | 0.05 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.89 | -0.04 | 0.89 | -0.04 | 0.51 | -0.05 |
| 2013 | 0.34 | 1.98 | 0.83 | 1.98 | 0.83 | 1.96 | 1.29 |
| 2014 | 0.10 | -0.32 | -1.39 | -0.32 | -1.39 | -0.52 | -1.20 |
| 2015 | -0.12 | -0.64 | -1.25 | -0.64 | -1.25 | -0.80 | -1.18 |
| 2016 | 0.21 | 1.86 | 1.14 | 1.86 | 1.14 | 1.89 | 1.46 |
| 2017 | -0.16 | 1.10 | 0.25 | 1.10 | 0.25 | 0.58 | 0.06 |
| 2018 | -0.14 | 0.29 | -0.49 | 0.29 | -0.49 | 0.26 | -0.22 |
| 2019 | 0.69 | 2.07 | 1.46 | 2.07 | 1.46 | 1.54 | 1.18 |
| 2020 | -0.01 | -0.79 | -1.19 | -0.79 | -1.19 | -0.88 | -1.12 |
| 2021 | -0.27 | -0.03 | -0.66 | -0.03 | -0.66 | -0.32 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 148% of the gross P&L (14% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.78% against 0.72%).
- Against the market: long side 0.38% a year (Sharpe 0.38), short side 0.35% (Sharpe 0.33; positive = its names lagged the market); long share 52%. Raw: long 8.25%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 0.84% | 1.11 | 0.32 |
| mid | -5% | -0.04% | -0.05 | 0.33 |
| high | -11% | -0.08% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -8.1% | 2285 |
| OIS@2004-01-02 | OIS | 0.040% | 5.6% | 2075 |
| SAM@2004-01-02 | SAM | -0.038% | -5.2% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.037% | -5.1% | 442 |
| OSTK@2004-01-02 | OSTK | 0.036% | 5.0% | 2181 |
| NVTA@2015-02-12 | NVTA | -0.036% | -5.0% | 819 |
| CDIS@2004-01-02 | HLX | 0.034% | 4.7% | 1968 |
| VRX@2004-01-02 | BHC | 0.033% | 4.6% | 2517 |
| RUN@2015-08-05 | RUN | -0.032% | -4.4% | 1300 |
| FMI@2013-09-25 |  | -0.031% | -4.3% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2051% | -2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1417% | -2.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1362% | -1.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00150 | 86.9% | -0.1306% | -1.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00138 | 92.6% | -0.1275% | -1.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00141 | -78.8% | 0.1114% | 1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00116 | 95.1% | 0.1105% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00111 | 95.2% | -0.1060% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00119 | -87.3% | 0.1039% | 1.4% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00117 | 87.7% | 0.1029% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.01 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **66,117**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
