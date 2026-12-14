# dx_jump_drift_d_id

Diagnostic: jump_drift with id jumps only (W=63).

Family D, catalogue idea M7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -1.15 |
| IC t-stat (Newey-West, 10 lags) | -3.13 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.70** |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | -0.17% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.01 | 0.01 | -0.01 | 0.04 | 0.02 | -0.02 | 0.03 | 0.04 | -0.08 | 0.00 | -0.15 | 0.00 | 0.01 | 0.04 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | -0.28 | -2.01% | 1.44% | 11.4% |
| 2 | -1.22 | -0.30 | -1.40% | 0.81% | 6.4% |
| 5 | -1.01 | -0.26 | -1.16% | 0.61% | 4.9% |
| 10 | -0.85 | -0.19 | -0.98% | 0.51% | 4.1% |
| 20 | -0.70 | -0.12 | -0.82% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.24 | -0.23 | -0.23 | -0.22 | -0.23 | -0.23 | -0.20 | -0.19 | -0.18 | -0.19 | -0.19 | -0.15 | -0.13 | -0.14 | -0.13 | -0.13 | -0.12 | -0.11 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | -0.01 | -0.57 |
| 2013 | -0.18 | -0.08 | -0.69 |
| 2014 | -0.51 | -0.36 | -0.98 |
| 2015 | -0.42 | -2.54 | -3.11 |
| 2016 | 0.03 | -0.26 | -0.81 |
| 2017 | -0.51 | -0.07 | -0.70 |
| 2018 | -0.04 | 1.89 | 1.34 |
| 2019 | -0.11 | 0.45 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.05 | -0.48 |
