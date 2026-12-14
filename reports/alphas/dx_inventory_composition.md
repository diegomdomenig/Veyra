# dx_inventory_composition

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=4, rank].

Family D, catalogue idea FN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 1.30% / -1.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | 0.06 | -0.00 | 0.03 | 0.04 | 0.10 | 0.01 | 0.08 | 0.00 | 0.02 | -0.05 | -0.09 | -0.09 | 0.05 | 0.03 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.15 | -0.37% | 0.46% | 3.6% |
| 2 | -0.19 | 0.08 | -0.44% | 0.37% | 2.9% |
| 5 | -0.20 | 0.06 | -0.46% | 0.34% | 2.7% |
| 10 | -0.18 | 0.07 | -0.42% | 0.33% | 2.6% |
| 20 | -0.15 | 0.09 | -0.35% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.20 | 0.20 | 0.18 | 0.17 | 0.17 | 0.17 | 0.14 | 0.14 | 0.16 | 0.15 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 0.25 | 0.01 |
| 2013 | -0.07 | 0.67 | 0.41 |
| 2014 | 0.34 | 0.46 | 0.19 |
| 2015 | 0.27 | 0.90 | 0.63 |
| 2016 | -0.07 | -0.41 | -0.64 |
| 2017 | -0.03 | -0.67 | -0.92 |
| 2018 | 0.59 | 0.63 | 0.41 |
| 2019 | 0.20 | -0.96 | -1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.29 | 0.14 |
