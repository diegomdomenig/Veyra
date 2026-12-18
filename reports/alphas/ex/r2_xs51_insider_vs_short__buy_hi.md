# r2_xs51_insider_vs_short__buy_hi

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; 1 for names with IB >= 1 and SHT > 0 (insider buys in the more shorted half), 0 elsewhere; position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1662% / 23% / 154% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0103 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 0.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.13 |
| residual Sharpe after momentum and reversal | 0.20 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.18 |
| rank IC x 100 | 0.65 | 0.13 |
| IC t-stat | 3.58 | 1.14 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.38 |
| Sharpe, gross, best-net half-life | -0.07 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.18 |
| best-net half-life | 20 | 40 |
| style R² | 0.31 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.20** | -0.18 | 0.03 | 0.16 |
| unsmoothed (h0) | 0.08 | 0.20 | -0.18 | 0.03 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.14 | -0.10 | -0.04 | -0.02 | 0.16 | -0.44 | -0.06 | -0.22 | -0.06 | 0.21 | 0.26 | 0.24 | 0.31 | -0.13 | 0.31 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.08 | -0.94% | 0.86% | 6.8% |
| 2 | -0.46 | -0.05 | -0.99% | 0.63% | 5.0% |
| 5 | -0.45 | -0.08 | -0.96% | 0.54% | 4.3% |
| 10 | -0.41 | -0.07 | -0.87% | 0.48% | 3.8% |
| 20 | -0.38 | -0.07 | -0.82% | 0.41% | 3.3% |
| 40 | -0.39 | -0.10 | -0.81% | 0.36% | 2.9% |
| 60 | -0.40 | -0.12 | -0.83% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.63 | 0.66 | 0.66 | 0.67 | 0.67 | 0.65 | 0.66 | 0.65 | 0.64 | 0.67 | 0.66 | 0.67 | 0.68 | 0.70 | 0.68 | 0.64 | 0.66 | 0.66 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | -1.21 | -1.82 | -1.21 | -1.82 | -1.39 | -1.74 |
| 2013 | 1.06 | 1.16 | 0.49 | 1.16 | 0.49 | 1.13 | 0.75 |
| 2014 | 0.55 | -1.04 | -1.68 | -1.04 | -1.68 | -1.22 | -1.60 |
| 2015 | 0.69 | -0.64 | -1.12 | -0.64 | -1.12 | -0.86 | -1.12 |
| 2016 | -0.13 | 1.31 | 0.73 | 1.31 | 0.73 | 1.95 | 1.61 |
| 2017 | 0.28 | -0.17 | -0.72 | -0.17 | -0.72 | 0.14 | -0.18 |
| 2018 | 0.38 | -0.08 | -0.61 | -0.08 | -0.61 | -0.38 | -0.70 |
| 2019 | 0.94 | 1.14 | 0.68 | 1.14 | 0.68 | 1.07 | 0.77 |
| 2020 | 1.00 | 0.68 | 0.22 | 0.68 | 0.22 | -0.11 | -0.41 |
| 2021 | 1.08 | -0.37 | -0.80 | -0.37 | -0.80 | -0.72 | -1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: 1662% of the gross P&L (23% of the absolute contributions); top 10 names: 154%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.45% against 0.17%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side 0.26% (Sharpe 0.14; positive = its names lagged the market); long share -65%. Raw: long 7.77%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -469% | -0.79% | -0.52 | 0.33 |
| mid | 377% | 0.63% | 0.42 | 0.36 |
| high | 192% | 0.32% | 0.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NIHD@2004-01-02 | NIHD | -0.083% | -49.5% | 420 |
| CLR@2007-05-15 | CLR | 0.076% | 45.2% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.071% | 42.3% | 2181 |
| REXX@2007-07-25 | REXX | -0.070% | -41.8% | 839 |
| VSTO@2015-02-10 | VSTO | 0.070% | 41.5% | 1491 |
| MWK@2019-06-12 | ATER | -0.069% | -41.3% | 169 |
| CVM@2004-01-02 | CVM | 0.068% | 40.7% | 588 |
| ARVN@2018-09-27 | ARVN | 0.066% | 39.5% | 525 |
| VRX@2004-01-02 | BHC | 0.066% | 39.3% | 2517 |
| TCBI@2004-01-02 | TCBI | 0.064% | 37.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00485 | 95.1% | 0.4612% | 27.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00545 | -62.3% | -0.3397% | -20.2% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00611 | -54.9% | -0.3355% | -20.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00443 | 72.5% | 0.3212% | 19.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00346 | 87.7% | 0.3035% | 18.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00492 | -59.5% | -0.2930% | -17.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00447 | -64.0% | -0.2864% | -17.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00444 | 62.1% | 0.2757% | 16.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00374 | 70.5% | 0.2638% | 15.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00323 | 81.4% | 0.2628% | 15.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.53 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **66,243**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
