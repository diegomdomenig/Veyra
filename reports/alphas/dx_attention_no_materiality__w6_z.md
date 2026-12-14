# dx_attention_no_materiality__w6_z

Attention without materiality: minus (rank of abnormal Benzinga article count + rank of abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality over w sessions), only after a positive w-session return (0 otherwise) [w=6, z].

Family D, catalogue idea AT4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 10.4% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year | -0.08% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.17 | 0.00 | -0.18 | 0.01 | 0.31 | -0.45 | -0.26 | -0.19 | -0.16 | 0.14 | 0.22 | 0.08 | 0.18 | -0.08 | 0.44 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.03 | 1.13 | -7.13% | 8.88% | 70.5% |
| 2 | -1.55 | 1.00 | -2.78% | 4.32% | 34.3% |
| 5 | -0.92 | 0.77 | -1.65% | 2.78% | 22.1% |
| 10 | -0.64 | 0.54 | -1.18% | 1.91% | 15.2% |
| 20 | -0.54 | 0.27 | -1.04% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.05 | 0.23 | 0.15 | 0.06 | -0.05 | 0.05 | 0.06 | -0.07 | -0.28 | -0.22 | -0.10 | -0.06 | -0.19 | -0.12 | -0.14 | -0.09 | -0.18 | -0.24 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 1.94 | 0.97 |
| 2013 | 0.49 | 2.95 | 1.87 |
| 2014 | 0.05 | -0.61 | -1.50 |
| 2015 | 0.57 | -2.03 | -2.71 |
| 2016 | 0.28 | 0.71 | 0.02 |
| 2017 | 0.22 | 0.12 | -0.74 |
| 2018 | 0.14 | -0.21 | -0.98 |
| 2019 | -0.18 | 0.39 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.09 | 0.50 |
