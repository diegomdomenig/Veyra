# dx_inventory_composition__q8_rank

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=8, rank].

Family D, catalogue idea FN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **0.38** |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 2.27% / -0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 26% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.08 | -0.01 | 0.02 | 0.01 | 0.07 | 0.02 | 0.10 | -0.05 | 0.03 | -0.04 | -0.05 | -0.10 | 0.03 | 0.03 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.62 | 0.82% | 0.43% | 3.4% |
| 2 | 0.38 | 0.63 | 0.89% | 0.35% | 2.8% |
| 5 | 0.37 | 0.62 | 0.88% | 0.33% | 2.6% |
| 10 | 0.37 | 0.61 | 0.88% | 0.32% | 2.5% |
| 20 | 0.37 | 0.60 | 0.89% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.28 | 0.30 | 0.28 | 0.25 | 0.23 | 0.26 | 0.27 | 0.26 | 0.24 | 0.23 | 0.23 | 0.26 | 0.25 | 0.25 | 0.25 | 0.23 | 0.20 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -0.55 | -0.81 |
| 2013 | 1.00 | 2.94 | 2.67 |
| 2014 | 0.00 | 1.17 | 0.93 |
| 2015 | 0.10 | 1.42 | 1.16 |
| 2016 | 0.04 | -0.56 | -0.85 |
| 2017 | 0.43 | 1.22 | 0.95 |
| 2018 | -0.02 | -0.27 | -0.51 |
| 2019 | 0.54 | 0.12 | -0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.86 | 0.03 |
