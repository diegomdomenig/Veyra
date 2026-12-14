# dx_jump_drift_d_on

Diagnostic: jump_drift with on jumps only (W=63).

Family D, catalogue idea M7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.19% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.13 | 0.02 | 0.05 | -0.01 | 0.56 | 0.02 | 0.17 | 0.10 | -0.18 | -0.15 | -0.18 | -0.15 | 0.11 | 0.37 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.01 | -1.09% | 0.85% | 6.8% |
| 2 | -0.66 | -0.08 | -0.98% | 0.62% | 4.9% |
| 5 | -0.69 | -0.17 | -1.04% | 0.54% | 4.3% |
| 10 | -0.70 | -0.23 | -1.09% | 0.48% | 3.8% |
| 20 | -0.63 | -0.21 | -1.01% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.16 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.16 | 0.14 | 0.14 | 0.10 | 0.10 | 0.08 | 0.11 | 0.11 | 0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.16 | -0.49 | -0.87 |
| 2013 | 0.23 | 0.24 | -0.21 |
| 2014 | 0.15 | 0.28 | -0.20 |
| 2015 | 0.91 | 1.08 | 0.58 |
| 2016 | -0.31 | -2.49 | -2.90 |
| 2017 | 0.39 | 0.96 | 0.56 |
| 2018 | -0.07 | 0.27 | -0.11 |
| 2019 | -0.38 | -1.16 | -1.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.14 | 0.30 |
