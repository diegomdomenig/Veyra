# rx_sim_pc_other126

Pseudo-conglomerate (NNLS style weights on leave-one-out SIC2 portfolios): 6-month return of the firm's other industries (propagation).

Family B, catalogue idea B10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.49** |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.49% / 0.94% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.11 | -0.15 | 0.13 | 0.01 | -0.11 | 0.41 | 0.08 | 0.17 | 0.15 | -0.10 | -0.10 | -0.11 | -0.05 | 0.00 | 0.26 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.81 | -0.10% | 1.38% | 11.0% |
| 2 | 0.26 | 0.74 | 0.49% | 0.64% | 5.1% |
| 5 | 0.33 | 0.72 | 0.61% | 0.47% | 3.7% |
| 10 | 0.40 | 0.75 | 0.73% | 0.39% | 3.1% |
| 20 | 0.49 | 0.81 | 0.88% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.48 | 0.50 | 0.51 | 0.50 | 0.50 | 0.50 | 0.49 | 0.52 | 0.49 | 0.52 | 0.53 | 0.50 | 0.50 | 0.50 | 0.51 | 0.51 | 0.54 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.61 | 0.21 | -0.13 |
| 2013 | 0.35 | 1.15 | 0.81 |
| 2014 | 0.60 | 2.14 | 1.74 |
| 2015 | 1.27 | 2.54 | 2.27 |
| 2016 | -0.05 | -0.20 | -0.51 |
| 2017 | 0.37 | 0.34 | -0.02 |
| 2018 | 0.26 | -0.49 | -0.82 |
| 2019 | 0.45 | 0.69 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.45 | 0.57 |
