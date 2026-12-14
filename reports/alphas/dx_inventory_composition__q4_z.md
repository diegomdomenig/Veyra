# dx_inventory_composition__q4_z

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=4, z].

Family D, catalogue idea FN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.05** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 1.95% / -1.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.12 | -0.01 | 0.04 | 0.02 | 0.14 | 0.00 | 0.13 | 0.01 | -0.00 | -0.10 | -0.17 | -0.13 | 0.07 | 0.08 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.06 | -0.54% | 0.55% | 4.4% |
| 2 | -0.08 | 0.10 | -0.29% | 0.43% | 3.4% |
| 5 | -0.08 | 0.09 | -0.30% | 0.40% | 3.2% |
| 10 | -0.07 | 0.09 | -0.27% | 0.38% | 3.0% |
| 20 | -0.05 | 0.11 | -0.20% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.26 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.23 | 0.23 | 0.22 | 0.23 | 0.22 | 0.20 | 0.19 | 0.19 | 0.19 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 0.31 | 0.14 |
| 2013 | 0.07 | 0.53 | 0.34 |
| 2014 | 0.46 | 0.03 | -0.14 |
| 2015 | 0.28 | 0.65 | 0.47 |
| 2016 | 0.07 | 0.41 | 0.26 |
| 2017 | -0.06 | -0.62 | -0.78 |
| 2018 | 0.42 | 0.76 | 0.63 |
| 2019 | 0.43 | -1.14 | -1.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.51 | 0.30 |
