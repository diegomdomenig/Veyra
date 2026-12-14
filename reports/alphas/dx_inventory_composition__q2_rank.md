# dx_inventory_composition__q2_rank

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=2, rank].

Family D, catalogue idea FN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 1.35% / -0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | 0.06 | 0.03 | 0.01 | 0.01 | 0.07 | -0.02 | 0.08 | 0.00 | 0.03 | -0.04 | -0.05 | -0.07 | 0.02 | 0.02 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.22 | -0.34% | 0.57% | 4.5% |
| 2 | -0.17 | 0.14 | -0.38% | 0.45% | 3.6% |
| 5 | -0.18 | 0.11 | -0.41% | 0.41% | 3.3% |
| 10 | -0.16 | 0.12 | -0.36% | 0.39% | 3.1% |
| 20 | -0.10 | 0.17 | -0.22% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.05 | 0.05 | 0.06 | 0.09 | 0.07 | 0.04 | 0.03 | 0.04 | 0.03 | 0.01 | 0.02 | 0.03 | 0.03 | 0.01 | 0.00 | 0.02 | -0.00 | 0.00 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 1.51 | 1.24 |
| 2013 | -0.35 | -0.20 | -0.48 |
| 2014 | -0.10 | 0.34 | 0.04 |
| 2015 | 0.03 | 0.24 | -0.05 |
| 2016 | -0.05 | 0.01 | -0.24 |
| 2017 | 0.19 | 0.73 | 0.44 |
| 2018 | 0.10 | -0.26 | -0.51 |
| 2019 | -0.01 | -0.85 | -1.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.17 | -0.09 |
