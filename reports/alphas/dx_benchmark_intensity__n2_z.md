# dx_benchmark_intensity__n2_z

Minus the 2-quarter change in the share held by quasi-indexers (13F filers with more than 1,000 positions) [n=2, z].

Family D, catalogue idea O17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.17% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | -0.08 | 0.11 | -0.07 | -0.04 | -0.29 | 0.02 | -0.08 | 0.02 | 0.05 | 0.08 | 0.03 | 0.13 | -0.05 | 0.13 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.48 | 0.01% | 0.51% | 4.0% |
| 2 | 0.06 | 0.50 | 0.09% | 0.45% | 3.6% |
| 5 | 0.11 | 0.53 | 0.17% | 0.41% | 3.3% |
| 10 | 0.08 | 0.48 | 0.13% | 0.39% | 3.1% |
| 20 | -0.03 | 0.35 | -0.05% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.00 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.04 | 0.04 | 0.05 | 0.06 | 0.06 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 2.00 | 1.58 |
| 2013 | -0.43 | -1.55 | -1.98 |
| 2014 | 0.04 | 0.77 | 0.29 |
| 2015 | -0.40 | -0.76 | -1.15 |
| 2016 | 0.25 | 1.63 | 1.23 |
| 2017 | -0.09 | -1.23 | -1.67 |
| 2018 | -0.10 | 0.82 | 0.40 |
| 2019 | 0.45 | 2.15 | 1.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.00 | -0.10 |
