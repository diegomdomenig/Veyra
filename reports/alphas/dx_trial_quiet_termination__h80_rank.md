# dx_trial_quiet_termination__h80_rank

Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; held h sessions [h=80, rank].

Family D, catalogue idea HC2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year | 1.42% / 0.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.00 | -0.01 | -0.06 | 0.02 | 0.06 | -0.01 | 0.03 | -0.01 | -0.05 | 0.02 | -0.01 | 0.02 | 0.04 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.25 | 0.70% | 0.46% | 3.6% |
| 2 | -0.11 | 0.02 | -0.75% | 0.65% | 5.1% |
| 5 | 0.06 | 0.18 | 0.37% | 0.57% | 4.5% |
| 10 | 0.17 | 0.29 | 1.02% | 0.48% | 3.8% |
| 20 | 0.05 | 0.18 | 0.27% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.72 | 0.75 | 0.79 | 0.76 | 0.79 | 0.82 | 0.75 | 0.73 | 0.73 | 0.75 | 0.71 | 0.74 | 0.76 | 0.82 | 0.81 | 0.77 | 0.73 | 0.73 | 0.71 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.47 | 1.11 | 0.92 |
| 2013 | 0.16 | -1.30 | -1.44 |
| 2014 | 0.74 | 0.94 | 0.78 |
| 2015 | 1.74 | 0.02 | -0.09 |
| 2016 | -0.18 | -0.27 | -0.39 |
| 2017 | 0.49 | 0.98 | 0.81 |
| 2018 | 1.09 | 0.90 | 0.81 |
| 2019 | -0.21 | 0.18 | 0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.56 | 0.42 |
