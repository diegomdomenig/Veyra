# dx_inst_persistence_flip__n4_z

Institutional demand: z of the last quarter's change in 13F ownership share minus z of the 4-quarter change before it [n=4, z].

Family D, catalogue idea O10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.96% / 0.38% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.04 | 0.08 | -0.01 | -0.03 | 0.02 | 0.32 | -0.10 | -0.03 | 0.04 | -0.07 | -0.04 | -0.02 | -0.06 | 0.01 | 0.15 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.69 | -0.37% | 1.74% | 13.8% |
| 2 | 0.16 | 0.66 | 0.37% | 0.89% | 7.0% |
| 5 | 0.18 | 0.59 | 0.40% | 0.68% | 5.4% |
| 10 | 0.08 | 0.45 | 0.19% | 0.58% | 4.6% |
| 20 | -0.02 | 0.31 | -0.05% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.27 | 0.27 | 0.29 | 0.30 | 0.30 | 0.25 | 0.26 | 0.28 | 0.25 | 0.22 | 0.19 | 0.14 | 0.11 | 0.10 | 0.12 | 0.15 | 0.10 | 0.05 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 0.06 | -0.39 |
| 2013 | 0.37 | 1.16 | 0.66 |
| 2014 | 0.23 | 0.45 | 0.02 |
| 2015 | 0.36 | 1.81 | 1.46 |
| 2016 | 0.60 | 1.43 | 1.07 |
| 2017 | 0.10 | -0.32 | -0.72 |
| 2018 | 0.38 | -0.79 | -1.21 |
| 2019 | 0.43 | 0.60 | 0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.37 | 0.40 |
