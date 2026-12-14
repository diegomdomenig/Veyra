# dx_attention_no_materiality

Attention without materiality: minus (rank of abnormal Benzinga article count + rank of abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality over w sessions), only after a positive w-session return (0 otherwise) [w=3, rank].

Family D, catalogue idea AT4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.70** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 15.0% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year | 0.14% / 0.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.19 | 0.03 | -0.18 | -0.00 | 0.32 | -0.47 | -0.36 | -0.20 | -0.17 | 0.14 | 0.21 | 0.08 | 0.18 | -0.08 | 0.51 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.94 | 0.86 | -10.58% | 11.86% | 94.1% |
| 2 | -2.30 | 1.12 | -4.38% | 6.26% | 49.7% |
| 5 | -1.30 | 0.94 | -2.49% | 4.05% | 32.1% |
| 10 | -0.87 | 0.66 | -1.73% | 2.79% | 22.1% |
| 20 | -0.70 | 0.33 | -1.45% | 1.89% | 15.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.09 | 0.16 | 0.10 | 0.09 | 0.06 | 0.01 | 0.07 | -0.14 | -0.13 | 0.06 | -0.12 | -0.20 | -0.40 | -0.08 | 0.03 | -0.06 | -0.14 | -0.17 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 1.52 | 0.36 |
| 2013 | -0.02 | 3.24 | 1.87 |
| 2014 | 0.19 | -0.82 | -1.96 |
| 2015 | 1.05 | -1.19 | -2.02 |
| 2016 | 0.43 | 0.45 | -0.45 |
| 2017 | -0.05 | 0.08 | -1.02 |
| 2018 | -0.21 | 0.17 | -0.84 |
| 2019 | 0.08 | 0.27 | -0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.04 | 0.61 |
