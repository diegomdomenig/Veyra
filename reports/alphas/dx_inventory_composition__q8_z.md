# dx_inventory_composition__q8_z

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=8, z].

Family D, catalogue idea FN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.47** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.62% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | 3.04% / -0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 26% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.12 | -0.04 | 0.02 | 0.00 | 0.09 | 0.02 | 0.12 | -0.05 | 0.03 | -0.08 | -0.11 | -0.12 | 0.07 | 0.05 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.63 | 1.50% | 0.49% | 3.9% |
| 2 | 0.47 | 0.65 | 1.62% | 0.40% | 3.2% |
| 5 | 0.45 | 0.63 | 1.57% | 0.37% | 2.9% |
| 10 | 0.43 | 0.61 | 1.52% | 0.36% | 2.8% |
| 20 | 0.43 | 0.60 | 1.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.32 | 0.33 | 0.32 | 0.30 | 0.31 | 0.32 | 0.33 | 0.34 | 0.31 | 0.29 | 0.29 | 0.31 | 0.30 | 0.30 | 0.30 | 0.28 | 0.25 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | 0.10 | -0.12 |
| 2013 | 1.11 | 2.39 | 2.18 |
| 2014 | 0.04 | 1.25 | 1.08 |
| 2015 | 0.31 | 1.22 | 1.03 |
| 2016 | 0.13 | 0.16 | -0.03 |
| 2017 | 0.42 | 0.61 | 0.41 |
| 2018 | -0.02 | 0.11 | -0.06 |
| 2019 | 0.54 | -0.37 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.94 | 0.15 |
