# dx_attention_no_materiality__w2_rank

Attention without materiality: minus (rank of abnormal Benzinga article count + rank of abnormal Wikipedia views over w sessions) x (1 - rank of the highest Jev v1 materiality over w sessions), only after a positive w-session return (0 otherwise) [w=2, rank].

Family D, catalogue idea AT4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 16.5% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year | 0.29% / 0.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.18 | 0.04 | -0.18 | -0.00 | 0.35 | -0.44 | -0.36 | -0.20 | -0.19 | 0.12 | 0.18 | 0.04 | 0.15 | -0.08 | 0.51 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.00 | 0.96 | -12.19% | 13.61% | 108.0% |
| 2 | -2.92 | 1.16 | -5.38% | 7.26% | 57.6% |
| 5 | -1.63 | 0.98 | -3.04% | 4.61% | 36.6% |
| 10 | -1.05 | 0.72 | -2.00% | 3.11% | 24.7% |
| 20 | -0.80 | 0.38 | -1.57% | 2.08% | 16.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | -0.05 | 0.05 | 0.05 | -0.05 | 0.09 | -0.02 | 0.04 | -0.08 | -0.22 | 0.10 | 0.02 | -0.18 | -0.28 | -0.33 | 0.09 | 0.03 | -0.17 | -0.21 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 1.25 | -0.05 |
| 2013 | 0.19 | 3.63 | 2.11 |
| 2014 | 0.36 | -0.90 | -2.21 |
| 2015 | 1.07 | -1.36 | -2.33 |
| 2016 | 0.94 | 0.46 | -0.55 |
| 2017 | -0.06 | 0.07 | -1.20 |
| 2018 | 0.20 | 0.41 | -0.73 |
| 2019 | -0.03 | 0.45 | -0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.82 |
