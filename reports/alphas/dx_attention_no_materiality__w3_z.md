# dx_attention_no_materiality__w3_z

Attention without materiality: minus (rank of abnormal Benzinga article count + rank of abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality over w sessions), only after a positive w-session return (0 otherwise) [w=3, z].

Family D, catalogue idea AT4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.74** |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 12.6% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year | -0.03% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.15 | 0.00 | -0.18 | 0.01 | 0.37 | -0.41 | -0.29 | -0.19 | -0.18 | 0.12 | 0.18 | 0.04 | 0.16 | -0.07 | 0.45 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.31 | 0.68 | -10.81% | 11.73% | 93.1% |
| 2 | -2.52 | 0.95 | -4.44% | 5.87% | 46.6% |
| 5 | -1.45 | 0.77 | -2.53% | 3.63% | 28.8% |
| 10 | -0.96 | 0.53 | -1.72% | 2.41% | 19.1% |
| 20 | -0.74 | 0.25 | -1.38% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.01 | 0.08 | 0.08 | 0.04 | 0.01 | -0.08 | 0.04 | -0.15 | -0.16 | 0.04 | -0.13 | -0.19 | -0.37 | -0.09 | 0.02 | -0.10 | -0.21 | -0.22 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 1.45 | 0.32 |
| 2013 | 0.00 | 3.65 | 2.40 |
| 2014 | 0.02 | -0.73 | -1.86 |
| 2015 | 0.89 | -1.31 | -2.14 |
| 2016 | 0.18 | -0.04 | -0.86 |
| 2017 | -0.27 | -0.31 | -1.36 |
| 2018 | -0.02 | 0.07 | -0.92 |
| 2019 | 0.04 | 0.15 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.12 | 0.50 |
