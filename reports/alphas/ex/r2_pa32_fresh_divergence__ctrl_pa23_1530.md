# r2_pa32_fresh_divergence__ctrl_pa23_1530

Control: the PA23 plain spread read at 15:30 of t (like-for-like with __1530).

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 11% / -13% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.66 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.02% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.32 |
| residual Sharpe after momentum and reversal | 0.49 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.33 |
| rank IC x 100 | -0.28 | -0.31 |
| IC t-stat | -1.66 | -1.58 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.94 |
| Sharpe, gross, best-net half-life | 0.20 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.03 |
| best-net half-life | 2 | 5 |
| style R² | 0.79 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.49** | -0.54 | 0.40 | 0.75 |
| unsmoothed (h0) | 0.32 | 0.49 | -0.54 | 0.40 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.33 | -0.08 | -0.09 | 0.08 | 0.16 | -0.71 | -0.37 | -0.21 | -0.34 | 0.30 | 0.37 | 0.27 | 0.27 | -0.18 | 0.79 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.32 | -1.33% | 2.14% | 17.0% |
| 2 | -0.17 | 0.20 | -0.57% | 1.02% | 8.1% |
| 5 | -0.18 | 0.10 | -0.63% | 0.73% | 5.8% |
| 10 | -0.24 | -0.01 | -0.85% | 0.57% | 4.5% |
| 20 | -0.31 | -0.13 | -1.20% | 0.45% | 3.6% |
| 40 | -0.38 | -0.22 | -1.52% | 0.38% | 3.0% |
| 60 | -0.40 | -0.26 | -1.67% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.41 | -0.41 | -0.43 | -0.46 | -0.47 | -0.45 | -0.45 | -0.46 | -0.46 | -0.46 | -0.45 | -0.46 | -0.48 | -0.49 | -0.50 | -0.51 | -0.53 | -0.52 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.36 | 0.40 | 1.36 | 0.40 | 1.26 | 0.77 |
| 2013 | -0.27 | -0.41 | -1.68 | -0.41 | -1.68 | -0.48 | -1.12 |
| 2014 | -0.11 | -0.06 | -1.21 | -0.06 | -1.21 | -0.16 | -0.75 |
| 2015 | -1.31 | -1.53 | -2.35 | -1.53 | -2.35 | -1.61 | -2.03 |
| 2016 | 0.37 | 1.85 | 0.83 | 1.85 | 0.83 | 1.77 | 1.24 |
| 2017 | -0.39 | -0.43 | -1.44 | -0.43 | -1.44 | -0.43 | -0.95 |
| 2018 | -0.73 | -0.26 | -1.23 | -0.26 | -1.23 | -0.51 | -1.00 |
| 2019 | 0.23 | 0.74 | -0.07 | 0.74 | -0.07 | 0.79 | 0.38 |
| 2020 | -0.22 | 1.01 | 0.62 | 1.01 | 0.62 | 0.75 | 0.55 |
| 2021 | -0.55 | 0.15 | -0.59 | 0.15 | -0.59 | 0.01 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: 144% of the gross P&L (11% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.14% against 1.06%).
- Against the market: long side 0.93% a year (Sharpe 0.55), short side 0.14% (Sharpe 0.08; positive = its names lagged the market); long share 87%. Raw: long 8.81%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.96% | 0.79 | 0.32 |
| mid | -9% | -0.10% | -0.08 | 0.34 |
| high | 19% | 0.20% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.051% | -4.8% | 2272 |
| IFSIA@2004-01-02 | TILE | 0.032% | 3.0% | 2499 |
| RH@2012-11-02 | RH | -0.031% | -3.0% | 2034 |
| LNG@2004-01-02 | LNG | -0.030% | -2.8% | 2477 |
| CHGO@2004-01-02 | BJRI | -0.030% | -2.8% | 2496 |
| SGMO@2004-01-02 | SGMO | 0.030% | 2.8% | 1807 |
| AMC@2013-12-18 | AMC | -0.030% | -2.8% | 1461 |
| INSM@2004-01-02 | INSM | 0.030% | 2.8% | 1993 |
| TLRY@2018-07-19 | TLRY | -0.030% | -2.8% | 549 |
| SGMS@2004-01-02 | SGMS | -0.029% | -2.8% | 2473 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1848% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1716% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1482% | 1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1434% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00117 | 119.6% | 0.1396% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00048 | 281.1% | -0.1356% | -1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00160 | -81.2% | 0.1299% | 1.2% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00096 | 130.0% | 0.1250% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1164% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00089 | 112.4% | -0.0998% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.39 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **73,901**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
