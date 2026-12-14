# dx_trial_quiet_termination__h80_z

Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; held h sessions [h=80, z].

Family D, catalogue idea HC2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 1.16% / 0.55% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 75% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.01 | -0.05 | -0.04 | 0.04 | 0.09 | 0.00 | 0.04 | -0.01 | -0.06 | -0.00 | -0.04 | 0.02 | 0.05 | 0.03 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.21 | 0.51% | 0.46% | 3.7% |
| 2 | 0.11 | 0.23 | 0.69% | 0.45% | 3.5% |
| 5 | 0.17 | 0.28 | 1.02% | 0.41% | 3.3% |
| 10 | 0.15 | 0.26 | 0.87% | 0.39% | 3.1% |
| 20 | 0.03 | 0.14 | 0.16% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.70 | 0.74 | 0.77 | 0.76 | 0.77 | 0.81 | 0.76 | 0.75 | 0.76 | 0.77 | 0.74 | 0.77 | 0.78 | 0.81 | 0.80 | 0.76 | 0.73 | 0.73 | 0.71 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.47 | 1.35 | 1.18 |
| 2013 | 0.16 | -1.37 | -1.51 |
| 2014 | 0.51 | 0.52 | 0.38 |
| 2015 | 1.73 | -0.11 | -0.22 |
| 2016 | -0.23 | -0.39 | -0.48 |
| 2017 | 0.49 | 1.53 | 1.39 |
| 2018 | 1.07 | 0.79 | 0.71 |
| 2019 | -0.11 | -0.05 | -0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.96 | 0.51 | 0.38 |
