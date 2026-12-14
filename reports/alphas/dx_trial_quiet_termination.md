# dx_trial_quiet_termination

Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; held h sessions [h=40, rank].

Family D, catalogue idea HC2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 2.62 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.27** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year | 0.36% / 1.57% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.01 | -0.01 | -0.00 | 0.01 | 0.05 | 0.04 | 0.04 | -0.00 | -0.06 | -0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.40 | 1.32% | 0.48% | 3.8% |
| 2 | -0.10 | 0.04 | -0.79% | 0.82% | 6.5% |
| 5 | -0.07 | 0.06 | -0.51% | 0.67% | 5.3% |
| 10 | 0.14 | 0.27 | 0.92% | 0.57% | 4.5% |
| 20 | 0.20 | 0.32 | 1.14% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.76 | 0.62 | 0.67 | 0.65 | 0.66 | 0.63 | 0.59 | 0.66 | 0.75 | 0.80 | 0.79 | 0.87 | 0.90 | 0.91 | 0.80 | 0.78 | 0.78 | 0.78 | 0.80 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.35 | 1.61 | 1.31 |
| 2013 | 0.13 | -0.76 | -0.91 |
| 2014 | 1.59 | -0.33 | -0.47 |
| 2015 | 1.19 | -0.25 | -0.41 |
| 2016 | -0.99 | 0.74 | 0.64 |
| 2017 | 0.89 | 2.86 | 2.68 |
| 2018 | 0.63 | 0.36 | 0.30 |
| 2019 | 1.14 | 0.26 | 0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.44 | 0.64 | 0.66 |
