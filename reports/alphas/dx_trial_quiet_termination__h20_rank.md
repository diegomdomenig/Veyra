# dx_trial_quiet_termination__h20_rank

Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; held h sessions [h=20, rank].

Family D, catalogue idea HC2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year | 1.54% / -0.20% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.00 | -0.01 | -0.05 | 0.03 | 0.06 | -0.00 | 0.03 | -0.02 | -0.07 | 0.01 | 0.00 | 0.01 | 0.04 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.19 | 0.11% | 0.45% | 3.6% |
| 2 | 0.01 | 0.16 | 0.09% | 0.96% | 7.6% |
| 5 | -0.10 | 0.04 | -0.68% | 0.73% | 5.8% |
| 10 | -0.12 | 0.01 | -0.79% | 0.61% | 4.8% |
| 20 | 0.10 | 0.22 | 0.58% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.66 | 0.82 | 0.91 | 1.03 | 1.00 | 1.05 | 1.17 | 1.19 | 1.22 | 1.33 | 1.47 | 1.24 | 1.38 | 1.42 | 1.29 | 1.11 | 1.05 | 1.04 | 1.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.31 | 1.30 | 1.11 |
| 2013 | -0.14 | -1.49 | -1.64 |
| 2014 | 0.77 | 0.25 | 0.10 |
| 2015 | 0.92 | -0.23 | -0.34 |
| 2016 | 3.87 | -0.53 | -0.66 |
| 2017 | 0.27 | 1.39 | 1.23 |
| 2018 | 0.08 | 0.87 | 0.78 |
| 2019 | 0.80 | 0.20 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.21 | 0.33 | 0.54 |
