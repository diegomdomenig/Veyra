# r2_xs51_insider_vs_short__ctr_iabs_k1_z

Control: as __ctr_bear_flow_k1_z without the short condition: minus 1[IABS >= 1]; Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.40 / 1.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 15% / -7% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.83 |
| residual Sharpe after momentum and reversal | 1.40 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.74 |
| rank IC x 100 | 0.24 | 0.04 |
| IC t-stat | 2.75 | 0.48 |
| P&L t-stat, gross, unsmoothed | 2.50 | 2.62 |
| Sharpe, gross, best-net half-life | 0.51 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.21 |
| best-net half-life | 40 | 20 |
| style R² | 0.47 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **1.40** | -0.18 | -0.04 | 0.38 |
| unsmoothed (h0) | 0.78 | 1.40 | -0.18 | -0.04 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.13 | -0.04 | 0.01 | 0.00 | 0.10 | -0.64 | 0.00 | -0.29 | -0.15 | 0.24 | 0.23 | 0.05 | 0.15 | -0.19 | 0.47 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.78 | -0.12% | 0.93% | 7.4% |
| 2 | -0.04 | 0.63 | -0.06% | 0.67% | 5.3% |
| 5 | 0.02 | 0.60 | 0.02% | 0.56% | 4.4% |
| 10 | 0.06 | 0.59 | 0.09% | 0.49% | 3.9% |
| 20 | 0.10 | 0.56 | 0.14% | 0.42% | 3.3% |
| 40 | 0.10 | 0.51 | 0.15% | 0.36% | 2.8% |
| 60 | 0.10 | 0.49 | 0.15% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.25 | 0.23 | 0.25 | 0.24 | 0.23 | 0.24 | 0.24 | 0.25 | 0.26 | 0.26 | 0.27 | 0.27 | 0.25 | 0.24 | 0.22 | 0.24 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.92 | -0.20 | 0.92 | -0.20 | 0.04 | -0.50 |
| 2013 | 0.59 | 1.36 | -0.03 | 1.36 | -0.03 | 1.44 | 0.84 |
| 2014 | 0.40 | 0.29 | -0.93 | 0.29 | -0.93 | -0.21 | -0.76 |
| 2015 | 0.29 | -0.36 | -1.27 | -0.36 | -1.27 | -0.66 | -1.05 |
| 2016 | -0.10 | 1.54 | 0.57 | 1.54 | 0.57 | 1.75 | 1.33 |
| 2017 | 0.26 | 1.87 | 0.87 | 1.87 | 0.87 | 0.59 | 0.15 |
| 2018 | -0.08 | 0.48 | -0.53 | 0.48 | -0.53 | 0.75 | 0.24 |
| 2019 | 0.72 | 2.74 | 1.79 | 2.74 | 1.79 | 2.92 | 2.49 |
| 2020 | 0.36 | 0.27 | -0.26 | 0.27 | -0.26 | 0.16 | -0.13 |
| 2021 | -0.35 | -0.02 | -0.83 | -0.02 | -0.83 | -0.75 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 80% of the gross P&L (15% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 0.98% against 1.06%).
- Against the market: long side 0.42% a year (Sharpe 0.65), short side 0.65% (Sharpe 0.48; positive = its names lagged the market); long share 39%. Raw: long 8.28%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 1.12% | 1.20 | 0.31 |
| mid | 1% | 0.01% | 0.01 | 0.32 |
| high | -7% | -0.07% | -0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -5.1% | 2285 |
| AXK@2004-01-02 | AXDX | 0.047% | 4.4% | 1302 |
| FLGT@2016-09-29 | FLGT | -0.044% | -4.1% | 442 |
| SGMS@2004-01-02 | SGMS | 0.044% | 4.1% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.043% | -4.0% | 819 |
| OIS@2004-01-02 | OIS | 0.042% | 4.0% | 2075 |
| RRGB@2004-01-02 | RRGB | 0.038% | 3.6% | 2517 |
| HZNP@2011-07-28 | HZNP | -0.037% | -3.5% | 2016 |
| RUN@2015-08-05 | RUN | -0.035% | -3.3% | 1300 |
| NVDA@2004-01-02 | NVDA | -0.035% | -3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1840% | -1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00176 | 92.6% | -0.1627% | -1.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00237 | 67.6% | 0.1603% | 1.5% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00272 | 58.6% | 0.1594% | 1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00173 | -87.3% | 0.1511% | 1.4% | yes |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00234 | -64.1% | 0.1502% | 1.4% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00204 | 73.1% | 0.1495% | 1.4% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00201 | -71.0% | 0.1429% | 1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00164 | 86.9% | -0.1428% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1361% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.04 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **67,951**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
