# dx_recall_cluster

Recall cluster: minus FDA Class I (3) and Class II (1) recalls over w sessions per $bn of TTM revenue, firms with a recall in the last 3 years [w=252, rank].

Family D, catalogue idea HC8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.66** |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 2.66% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 1.96% / 1.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.07 | 0.10 | 0.03 | -0.09 | 0.06 | 0.03 | -0.01 | 0.08 | 0.03 | -0.08 | 0.05 | -0.02 | 0.03 | 0.04 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.74 | 2.38% | 0.49% | 3.9% |
| 2 | 0.66 | 0.81 | 2.66% | 0.37% | 3.0% |
| 5 | 0.63 | 0.78 | 2.60% | 0.34% | 2.7% |
| 10 | 0.61 | 0.75 | 2.53% | 0.33% | 2.6% |
| 20 | 0.60 | 0.73 | 2.46% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.02 | -0.07 | -0.06 | -0.05 | -0.05 | -0.07 | -0.09 | -0.05 | -0.09 | -0.10 | -0.09 | -0.12 | -0.10 | -0.10 | -0.07 | -0.11 | -0.17 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 0.67 | 0.49 |
| 2013 | 0.12 | 1.03 | 0.85 |
| 2014 | -0.14 | -0.52 | -0.70 |
| 2015 | 0.74 | 1.40 | 1.26 |
| 2016 | 0.46 | 0.31 | 0.19 |
| 2017 | -1.56 | -0.12 | -0.29 |
| 2018 | -0.01 | 1.96 | 1.82 |
| 2019 | 0.29 | 1.38 | 1.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
