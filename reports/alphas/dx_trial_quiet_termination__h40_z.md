# dx_trial_quiet_termination__h40_z

Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; held h sessions [h=40, z].

Family D, catalogue idea HC2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0095 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **0.34** |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | 1.20% / 1.59% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 50% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.02 | -0.04 | -0.04 | 0.03 | 0.08 | 0.01 | 0.06 | -0.01 | -0.07 | 0.01 | -0.03 | 0.02 | 0.04 | 0.03 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.43 | 1.49% | 0.48% | 3.8% |
| 2 | 0.20 | 0.31 | 1.21% | 0.48% | 3.8% |
| 5 | 0.34 | 0.46 | 2.07% | 0.44% | 3.5% |
| 10 | 0.33 | 0.44 | 1.92% | 0.41% | 3.2% |
| 20 | 0.17 | 0.29 | 0.86% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.95 | 0.74 | 0.60 | 0.66 | 0.64 | 0.65 | 0.63 | 0.60 | 0.67 | 0.75 | 0.81 | 0.80 | 0.88 | 0.92 | 0.92 | 0.81 | 0.79 | 0.80 | 0.80 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.35 | 1.45 | 1.29 |
| 2013 | 0.13 | -1.13 | -1.28 |
| 2014 | 1.59 | 0.41 | 0.27 |
| 2015 | 1.20 | -0.10 | -0.21 |
| 2016 | -1.35 | 0.28 | 0.16 |
| 2017 | 0.89 | 1.47 | 1.34 |
| 2018 | 0.61 | 0.80 | 0.71 |
| 2019 | 1.14 | 0.38 | 0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.40 | 0.62 | 0.63 |
