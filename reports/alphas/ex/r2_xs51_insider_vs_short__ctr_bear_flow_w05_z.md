# r2_xs51_insider_vs_short__ctr_bear_flow_w05_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 0.5, k = 2, H = 40; flow inputs throughout.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.15 / 1.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 26% / 2% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0024 / -1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.93 |
| residual Sharpe after momentum and reversal | 1.15 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.87 |
| rank IC x 100 | 0.34 | -0.03 |
| IC t-stat | 2.76 | -0.32 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.89 |
| Sharpe, gross, best-net half-life | 0.84 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.38 |
| best-net half-life | 40 | 20 |
| style R² | 0.12 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **1.15** | -0.08 | -0.06 | 0.06 |
| unsmoothed (h0) | 0.93 | 1.15 | -0.08 | -0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | 0.03 | 0.09 | -0.01 | -0.02 | 0.07 | -0.22 | 0.08 | -0.08 | -0.07 | 0.04 | 0.03 | -0.15 | -0.02 | -0.03 | 0.12 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.93 | -0.41% | 1.76% | 14.0% |
| 2 | -0.03 | 0.78 | -0.05% | 1.10% | 8.8% |
| 5 | 0.10 | 0.78 | 0.17% | 0.85% | 6.8% |
| 10 | 0.23 | 0.81 | 0.36% | 0.68% | 5.4% |
| 20 | 0.36 | 0.86 | 0.55% | 0.52% | 4.1% |
| 40 | 0.40 | 0.84 | 0.61% | 0.41% | 3.2% |
| 60 | 0.40 | 0.81 | 0.60% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.32 | 0.32 | 0.30 | 0.33 | 0.29 | 0.29 | 0.32 | 0.32 | 0.34 | 0.37 | 0.40 | 0.44 | 0.41 | 0.42 | 0.43 | 0.41 | 0.45 | 0.48 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.26 | 0.05 | 1.26 | 0.05 | 1.09 | 0.70 |
| 2013 | 0.59 | 0.94 | -0.99 | 0.94 | -0.99 | -0.01 | -0.60 |
| 2014 | 0.84 | 0.86 | -0.63 | 0.86 | -0.63 | -0.27 | -0.80 |
| 2015 | 0.64 | 0.49 | -0.68 | 0.49 | -0.68 | 0.44 | 0.04 |
| 2016 | -0.33 | 0.58 | -0.48 | 0.58 | -0.48 | 1.58 | 1.17 |
| 2017 | 0.16 | 2.09 | 0.79 | 2.09 | 0.79 | 1.32 | 0.87 |
| 2018 | -0.01 | -0.05 | -1.43 | -0.05 | -1.43 | 0.10 | -0.43 |
| 2019 | 0.68 | 3.39 | 2.25 | 3.39 | 2.25 | 2.79 | 2.40 |
| 2020 | 0.01 | 1.72 | 0.93 | 1.72 | 0.93 | 1.70 | 1.30 |
| 2021 | 0.41 | -1.83 | -2.96 | -1.83 | -2.96 | -1.24 | -1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 129% of the gross P&L (26% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.55% against 1.60%).
- Against the market: long side 0.61% a year (Sharpe 0.43), short side 0.99% (Sharpe 0.60; positive = its names lagged the market); long share 38%. Raw: long 8.48%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.25% | 0.94 | 0.30 |
| mid | 14% | 0.22% | 0.15 | 0.31 |
| high | 8% | 0.13% | 0.13 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.092% | 5.8% | 2328 |
| AXK@2004-01-02 | AXDX | 0.091% | 5.7% | 1302 |
| REXX@2007-07-25 | REXX | -0.075% | -4.7% | 839 |
| FMI@2013-09-25 |  | -0.074% | -4.6% | 862 |
| AMC@2013-12-18 | AMC | -0.068% | -4.3% | 1491 |
| PLCE@2004-01-02 | PLCE | 0.059% | 3.7% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.059% | -3.7% | 989 |
| KOD@2018-10-04 | KOD | 0.059% | 3.7% | 504 |
| MW@2004-01-02 | TLRD | 0.053% | 3.3% | 1948 |
| FLGT@2016-09-29 | FLGT | -0.052% | -3.3% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00427 | 199.7% | 0.8528% | 5.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00530 | 67.6% | 0.3581% | 2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00316 | 103.9% | -0.3286% | -2.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00539 | 58.7% | -0.3163% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00259 | 95.2% | -0.2464% | -1.5% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00546 | -44.1% | -0.2406% | -1.5% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00434 | 54.5% | -0.2363% | -1.5% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.00662 | -35.6% | 0.2358% | 1.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00366 | -64.1% | 0.2348% | 1.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00454 | -48.4% | 0.2200% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.14 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **67,349**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
