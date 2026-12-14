# dx_recall_cluster__w252_z

Recall cluster: minus FDA Class I (3) and Class II (1) recalls over w sessions per $bn of TTM revenue, firms with a recall in the last 3 years [w=252, z].

Family D, catalogue idea HC8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.58 |
| **Sharpe, net of 5 bps/side** | **0.48** |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 3.10% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 3.00% / 0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.07 | 0.11 | 0.01 | -0.02 | 0.07 | 0.00 | -0.01 | 0.05 | 0.01 | 0.00 | 0.05 | 0.02 | -0.01 | 0.02 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.51 | 2.85% | 0.56% | 4.4% |
| 2 | 0.48 | 0.58 | 3.10% | 0.43% | 3.4% |
| 5 | 0.46 | 0.56 | 3.02% | 0.39% | 3.1% |
| 10 | 0.44 | 0.53 | 2.88% | 0.37% | 3.0% |
| 20 | 0.41 | 0.51 | 2.62% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.38 | 0.35 | 0.33 | 0.31 | 0.38 | 0.28 | 0.29 | 0.30 | 0.31 | 0.26 | 0.32 | 0.32 | 0.29 | 0.27 | 0.28 | 0.28 | 0.26 | 0.14 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 1.22 | 1.07 |
| 2013 | 0.48 | 1.07 | 0.93 |
| 2014 | -0.25 | -0.87 | -0.99 |
| 2015 | 1.90 | 0.75 | 0.62 |
| 2016 | 0.65 | 0.08 | -0.03 |
| 2017 | -0.13 | -1.02 | -1.17 |
| 2018 | -0.29 | 2.11 | 2.01 |
| 2019 | 0.81 | 0.88 | 0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
