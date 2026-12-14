# dx_inventory_composition__q2_z

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=2, z].

Family D, catalogue idea FN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | 1.98% / -1.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.11 | 0.01 | 0.01 | 0.01 | 0.09 | -0.03 | 0.11 | 0.02 | -0.01 | -0.08 | -0.11 | -0.10 | 0.03 | 0.04 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.13 | -0.44% | 0.67% | 5.3% |
| 2 | -0.12 | 0.09 | -0.45% | 0.51% | 4.1% |
| 5 | -0.12 | 0.07 | -0.46% | 0.47% | 3.7% |
| 10 | -0.09 | 0.09 | -0.34% | 0.44% | 3.5% |
| 20 | -0.01 | 0.17 | -0.04% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.08 | 0.07 | 0.10 | 0.08 | 0.05 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.05 | 0.07 | 0.04 | 0.04 | 0.06 | 0.02 | 0.03 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 1.14 | 0.94 |
| 2013 | -0.20 | -0.36 | -0.55 |
| 2014 | -0.11 | 0.39 | 0.20 |
| 2015 | -0.04 | -0.03 | -0.24 |
| 2016 | 0.11 | -0.03 | -0.21 |
| 2017 | -0.02 | 1.00 | 0.81 |
| 2018 | 0.08 | 0.16 | 0.01 |
| 2019 | 0.38 | -0.69 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.39 | -0.06 |
