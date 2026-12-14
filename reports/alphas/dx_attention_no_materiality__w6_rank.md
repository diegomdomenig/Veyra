# dx_attention_no_materiality__w6_rank

Attention without materiality: minus (rank of abnormal Benzinga article count + rank of abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality over w sessions), only after a positive w-session return (0 otherwise) [w=6, rank].

Family D, catalogue idea AT4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 12.1% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year | 0.16% / 0.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.21 | 0.02 | -0.17 | -0.00 | 0.27 | -0.50 | -0.31 | -0.20 | -0.17 | 0.16 | 0.23 | 0.11 | 0.19 | -0.08 | 0.49 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.84 | 1.22 | -7.05% | 9.03% | 71.6% |
| 2 | -1.38 | 1.10 | -2.68% | 4.57% | 36.2% |
| 5 | -0.80 | 0.87 | -1.58% | 3.05% | 24.2% |
| 10 | -0.53 | 0.63 | -1.10% | 2.17% | 17.2% |
| 20 | -0.47 | 0.33 | -1.04% | 1.52% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.15 | 0.31 | 0.22 | 0.12 | 0.01 | 0.11 | 0.08 | -0.06 | -0.25 | -0.16 | -0.07 | -0.06 | -0.20 | -0.09 | -0.07 | -0.03 | -0.18 | -0.29 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 1.98 | 1.05 |
| 2013 | 0.43 | 2.35 | 1.26 |
| 2014 | 0.06 | -0.57 | -1.44 |
| 2015 | 0.48 | -2.00 | -2.66 |
| 2016 | 0.35 | 1.17 | 0.44 |
| 2017 | 0.29 | 0.38 | -0.47 |
| 2018 | 0.17 | -0.14 | -0.88 |
| 2019 | -0.06 | 0.56 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.11 | 0.51 |
