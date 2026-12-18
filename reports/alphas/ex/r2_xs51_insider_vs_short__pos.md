# r2_xs51_insider_vs_short__pos

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; score rk(INET) (1 + 2 max(SHT, 0) 1[IB >= 1]) - 1[IABS >= 2, build > 0] (1 + max(SHT, 0)); position inputs only (sir, u): no score before 2018.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 14% / -26% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 1.1% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.36 |
| residual Sharpe after momentum and reversal | 0.43 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.35 |
| rank IC x 100 | 0.12 | 0.05 |
| IC t-stat | 1.22 | 0.32 |
| P&L t-stat, gross, unsmoothed | 0.64 | 1.15 |
| Sharpe, gross, best-net half-life | 0.10 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.43** | -0.16 | 0.03 | 0.33 |
| unsmoothed (h0) | 0.21 | 0.43 | -0.16 | 0.03 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.18 | -0.16 | -0.10 | 0.08 | 0.00 | -0.55 | -0.05 | -0.30 | -0.17 | 0.36 | 0.27 | 0.25 | 0.24 | -0.28 | 0.42 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.21 | -0.16% | 0.33% | 2.6% |
| 2 | -0.13 | 0.12 | -0.17% | 0.24% | 1.9% |
| 5 | -0.13 | 0.09 | -0.18% | 0.21% | 1.7% |
| 10 | -0.12 | 0.08 | -0.17% | 0.19% | 1.5% |
| 20 | -0.10 | 0.08 | -0.15% | 0.17% | 1.3% |
| 40 | -0.07 | 0.09 | -0.10% | 0.15% | 1.2% |
| 60 | -0.06 | 0.10 | -0.09% | 0.14% | 1.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.10 | 0.12 | 0.12 | 0.11 | 0.12 | 0.10 | 0.10 | 0.06 | 0.07 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.09 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.02 | 0.70 | 0.01 | 0.70 | 0.01 | 0.97 | 0.61 |
| 2019 | 0.70 | 2.10 | 1.48 | 2.10 | 1.48 | 1.71 | 1.44 |
| 2020 | 0.00 | -0.66 | -1.07 | -0.66 | -1.07 | -0.61 | -0.82 |
| 2021 | -0.23 | -0.04 | -0.68 | -0.04 | -0.68 | -0.65 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 105% of the gross P&L (14% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.29% against 0.26%).
- Against the market: long side 0.12% a year (Sharpe 0.15), short side 0.14% (Sharpe 0.18; positive = its names lagged the market); long share 47%. Raw: long 3.50%, short -3.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 162% | 0.42% | 0.77 | 0.12 |
| mid | -54% | -0.14% | -0.22 | 0.12 |
| high | -8% | -0.02% | -0.04 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -23.2% | 707 |
| OSTK@2004-01-02 | OSTK | 0.052% | 20.2% | 876 |
| FLGT@2016-09-29 | FLGT | -0.037% | -14.3% | 442 |
| OIS@2004-01-02 | OIS | 0.037% | 14.1% | 497 |
| NVTA@2015-02-12 | NVTA | -0.036% | -13.8% | 819 |
| CDIS@2004-01-02 | HLX | 0.035% | 13.3% | 497 |
| RUN@2015-08-05 | RUN | -0.031% | -12.0% | 939 |
| CVM@2004-01-02 | CVM | 0.031% | 12.0% | 588 |
| ARWR@2004-09-03 | ARWR | -0.030% | -11.5% | 939 |
| RUBI@2014-04-02 | MGNI | -0.027% | -10.5% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00155 | 134.8% | -0.2091% | -8.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00156 | 92.7% | -0.1444% | -5.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1309% | -5.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00133 | 92.6% | -0.1227% | -4.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00129 | 95.1% | 0.1223% | 4.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1074% | -4.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00122 | 81.4% | 0.0994% | 3.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00141 | 68.6% | -0.0970% | -3.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00114 | 85.2% | -0.0970% | -3.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00141 | 67.9% | -0.0959% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.02 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **65,921**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
