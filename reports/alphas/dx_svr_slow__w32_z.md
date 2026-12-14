# dx_svr_slow__w32_z

Minus the 32-session mean of FINRA SVR, residual on the mean TRF share of volume (persistent level of short-sale flow) [w=32, z].

Family D, catalogue idea S1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, best half-life | 1.15 |
| **Sharpe, net of 5 bps/side** | **0.73** |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.68 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 1.03% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.01 | 0.07 | -0.05 | -0.09 | 0.23 | -0.10 | 0.16 | 0.06 | -0.14 | 0.03 | -0.06 | 0.10 | 0.04 | 0.13 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 1.29 | 0.63% | 0.98% | 7.7% |
| 2 | 0.65 | 1.26 | 0.93% | 0.62% | 5.0% |
| 5 | 0.71 | 1.24 | 1.01% | 0.50% | 4.0% |
| 10 | 0.72 | 1.18 | 1.02% | 0.42% | 3.3% |
| 20 | 0.73 | 1.15 | 1.05% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.24 | 0.22 | 0.23 | 0.24 | 0.25 | 0.25 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 | 0.23 | 0.23 | 0.22 | 0.21 | 0.21 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 1.79 | 1.34 |
| 2013 | 0.56 | 1.00 | 0.49 |
| 2014 | 0.85 | 2.14 | 1.71 |
| 2015 | 0.32 | 1.70 | 1.27 |
| 2016 | 0.36 | 0.69 | 0.36 |
| 2017 | 0.24 | 2.54 | 2.12 |
| 2018 | -0.48 | -0.58 | -0.96 |
| 2019 | -0.21 | 0.41 | -0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.40 | 0.37 |
