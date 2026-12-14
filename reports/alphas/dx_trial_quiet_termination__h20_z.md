# dx_trial_quiet_termination__h20_z

Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; held h sessions [h=20, z].

Family D, catalogue idea HC2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **0.24** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 1.35% / 0.76% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.01 | -0.03 | -0.05 | 0.04 | 0.09 | 0.01 | 0.07 | -0.01 | -0.08 | -0.01 | -0.02 | 0.01 | 0.04 | 0.03 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.21 | 0.20% | 0.45% | 3.5% |
| 2 | 0.11 | 0.24 | 0.70% | 0.49% | 3.9% |
| 5 | 0.24 | 0.36 | 1.40% | 0.45% | 3.6% |
| 10 | 0.22 | 0.34 | 1.16% | 0.40% | 3.1% |
| 20 | 0.09 | 0.23 | 0.39% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.64 | 0.80 | 0.89 | 1.01 | 0.99 | 1.04 | 1.17 | 1.19 | 1.22 | 1.34 | 1.46 | 1.23 | 1.38 | 1.42 | 1.29 | 1.11 | 1.06 | 1.04 | 1.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.31 | 1.57 | 1.41 |
| 2013 | -0.15 | -1.34 | -1.49 |
| 2014 | 0.77 | 0.34 | 0.20 |
| 2015 | 0.92 | -0.15 | -0.26 |
| 2016 | 3.54 | 0.04 | -0.09 |
| 2017 | 0.27 | 1.73 | 1.60 |
| 2018 | 0.08 | 0.81 | 0.71 |
| 2019 | 0.80 | -0.31 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.19 | 0.30 | 0.52 |
