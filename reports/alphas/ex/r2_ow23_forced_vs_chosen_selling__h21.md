# r2_ow23_forced_vs_chosen_selling__h21

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); all ACT filers, live 21 sessions (control).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 22% / 7% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.73 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.84 |
| residual Sharpe after momentum and reversal | 0.66 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.82 |
| rank IC x 100 | 0.02 | 0.05 |
| IC t-stat | 0.16 | 0.52 |
| P&L t-stat, gross, unsmoothed | 2.23 | 2.58 |
| Sharpe, gross, best-net half-life | -0.00 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.66** | 0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.70 | 0.66 | 0.05 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | -0.02 | 0.05 | -0.06 | 0.09 | 0.19 | -0.01 | 0.07 | 0.06 | -0.08 | 0.01 | 0.00 | 0.12 | 0.01 | 0.09 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 0.70 | -2.92% | 3.85% | 30.6% |
| 2 | -0.97 | 0.53 | -1.55% | 2.14% | 17.0% |
| 5 | -0.70 | 0.37 | -1.08% | 1.41% | 11.2% |
| 10 | -0.66 | 0.18 | -0.98% | 1.00% | 7.9% |
| 20 | -0.63 | 0.04 | -0.91% | 0.71% | 5.7% |
| 40 | -0.52 | 0.02 | -0.75% | 0.54% | 4.3% |
| 60 | -0.49 | -0.00 | -0.72% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | -0.06 | -0.09 | -0.05 | -0.10 | 0.02 | 0.12 | 0.17 | 0.23 | 0.18 | 0.08 | 0.12 | 0.13 | 0.04 | 0.19 | 0.15 | 0.07 | 0.08 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | 1.95 | -1.07 | 1.95 | -1.07 | 0.21 | -0.38 |
| 2013 | 0.38 | 1.61 | -1.37 | 1.61 | -1.37 | 0.34 | -0.29 |
| 2014 | -0.25 | 0.93 | -1.75 | 0.93 | -1.75 | -0.45 | -1.01 |
| 2015 | -0.03 | -0.78 | -3.29 | -0.78 | -3.29 | 0.06 | -0.46 |
| 2016 | 0.21 | 1.16 | -1.46 | 1.16 | -1.46 | -1.16 | -1.67 |
| 2017 | 0.52 | 1.09 | -1.73 | 1.09 | -1.73 | 0.23 | -0.27 |
| 2018 | 0.04 | 0.99 | -1.58 | 0.99 | -1.58 | -0.91 | -1.46 |
| 2019 | 0.29 | 0.01 | -2.38 | 0.01 | -2.38 | 0.35 | -0.16 |
| 2020 | 0.01 | 0.28 | -1.44 | 0.28 | -1.44 | 0.85 | 0.49 |
| 2021 | -0.60 | 0.51 | -1.47 | 0.51 | -1.47 | -0.04 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 12% of the gross P&L (22% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.13% against 1.18%).
- Against the market: long side 0.71% a year (Sharpe 0.48), short side 0.46% (Sharpe 0.31; positive = its names lagged the market); long share 61%. Raw: long 8.51%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.12% | 0.11 | 0.29 |
| mid | 71% | 0.83% | 0.68 | 0.33 |
| high | 19% | 0.22% | 0.19 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.061% | -5.1% | 695 |
| SVU@2004-01-02 |  | 0.050% | 4.2% | 1205 |
| CRK@2004-01-02 | CRK | -0.048% | -4.1% | 828 |
| ANF@2004-01-02 | ANF | 0.048% | 4.1% | 2501 |
| EDIT@2016-02-03 | EDIT | 0.046% | 3.9% | 1219 |
| HP@2004-01-02 | HP | 0.045% | 3.9% | 2501 |
| WVE@2015-11-11 | WVE | -0.044% | -3.7% | 632 |
| X@2004-01-02 | X | 0.044% | 3.7% | 2501 |
| JWN@2004-01-02 | JWN | -0.042% | -3.6% | 2501 |
| CROX@2006-02-08 | CROX | 0.042% | 3.6% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00392 | 83.0% | 0.3254% | 2.8% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.00530 | -49.1% | 0.2605% | 2.2% |  |
| 2020-04-01 | CNK@2007-04-24 | CNK | -0.01107 | -21.2% | 0.2346% | 2.0% |  |
| 2015-10-05 | NAV@2004-01-02 | NAV | -0.01232 | 18.7% | -0.2309% | -2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00217 | 106.0% | 0.2298% | 2.0% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | -0.00548 | -39.7% | 0.2176% | 1.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00228 | 92.5% | 0.2108% | 1.8% |  |
| 2012-12-20 | NYX@2006-03-08 | NYX | -0.00617 | 34.1% | -0.2103% | -1.8% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.00494 | 40.2% | -0.1987% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1967% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.05 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **27,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
