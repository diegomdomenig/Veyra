# pca_s_fast

PCA s-score only where the fitted half-life is at most 10 sessions.

Family A, catalogue idea A13,A14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.90 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 10.5% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year | 0.66% / 0.51% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.12 | 0.03 | -0.09 | 0.00 | 0.10 | -0.02 | -0.22 | 0.01 | -0.05 | 0.03 | 0.06 | 0.01 | 0.03 | -0.02 | 0.07 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.12 | 0.87 | -4.38% | 5.36% | 42.5% |
| 2 | -0.56 | 1.07 | -0.71% | 1.83% | 14.5% |
| 5 | -0.34 | 0.90 | -0.43% | 1.33% | 10.5% |
| 10 | -0.36 | 0.66 | -0.47% | 1.08% | 8.6% |
| 20 | -0.42 | 0.44 | -0.56% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.11 | 0.06 | 0.10 | 0.14 | 0.24 | 0.19 | 0.16 | 0.12 | 0.07 | 0.09 | 0.05 | 0.06 | 0.09 | 0.08 | 0.16 | 0.09 | 0.08 | 0.09 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.65 | 0.34 |
| 2013 | 0.46 | 1.79 | 0.45 |
| 2014 | 0.29 | 0.15 | -1.18 |
| 2015 | -0.03 | -0.18 | -1.48 |
| 2016 | 0.43 | 1.11 | 0.09 |
| 2017 | 0.06 | 0.17 | -1.17 |
| 2018 | 0.32 | 1.08 | -0.07 |
| 2019 | -0.02 | 1.32 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.17 | 0.40 |
