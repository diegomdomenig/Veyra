# dx_recall_cluster__w504_z

Recall cluster: minus FDA Class I (3) and Class II (1) recalls over w sessions per $bn of TTM revenue, firms with a recall in the last 3 years [w=504, z].

Family D, catalogue idea HC8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.44** |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 2.86% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 3.08% / 0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | -0.06 | 0.09 | 0.02 | -0.01 | 0.09 | -0.00 | -0.03 | 0.05 | 0.01 | 0.02 | 0.04 | 0.03 | -0.01 | 0.03 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.42 | 2.38% | 0.49% | 3.9% |
| 2 | 0.44 | 0.53 | 2.86% | 0.38% | 3.1% |
| 5 | 0.43 | 0.52 | 2.84% | 0.36% | 2.9% |
| 10 | 0.42 | 0.51 | 2.76% | 0.35% | 2.8% |
| 20 | 0.41 | 0.50 | 2.61% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.33 | 0.33 | 0.29 | 0.27 | 0.31 | 0.21 | 0.26 | 0.23 | 0.22 | 0.17 | 0.12 | 0.13 | 0.11 | 0.12 | 0.11 | 0.06 | 0.07 | -0.01 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 1.22 | 1.07 |
| 2013 | 0.57 | 1.04 | 0.90 |
| 2014 | -0.30 | -1.08 | -1.21 |
| 2015 | 1.43 | 0.27 | 0.14 |
| 2016 | -0.10 | 0.16 | 0.05 |
| 2017 | 0.38 | -0.59 | -0.74 |
| 2018 | 0.13 | 1.75 | 1.67 |
| 2019 | 0.43 | 0.81 | 0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
