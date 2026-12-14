# dx_svr_slow__w32_rank

Minus the 32-session mean of FINRA SVR, residual on the mean TRF share of volume (persistent level of short-sale flow) [w=32, rank].

Family D, catalogue idea S1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, best half-life | 1.22 |
| **Sharpe, net of 5 bps/side** | **0.79** |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.74 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 1.05% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | -0.01 | 0.08 | -0.05 | -0.10 | 0.23 | -0.09 | 0.16 | 0.06 | -0.13 | 0.03 | -0.04 | 0.10 | 0.04 | 0.13 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 1.37 | 0.67% | 0.93% | 7.4% |
| 2 | 0.70 | 1.33 | 0.94% | 0.60% | 4.8% |
| 5 | 0.76 | 1.31 | 1.02% | 0.49% | 3.9% |
| 10 | 0.77 | 1.26 | 1.04% | 0.41% | 3.2% |
| 20 | 0.79 | 1.22 | 1.09% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.24 | 0.23 | 0.22 | 0.23 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.24 | 0.23 | 0.23 | 0.22 | 0.22 | 0.21 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | 1.89 | 1.42 |
| 2013 | 0.55 | 1.10 | 0.58 |
| 2014 | 0.85 | 2.28 | 1.82 |
| 2015 | 0.31 | 1.67 | 1.23 |
| 2016 | 0.36 | 0.74 | 0.40 |
| 2017 | 0.25 | 2.69 | 2.24 |
| 2018 | -0.49 | -0.57 | -0.96 |
| 2019 | -0.20 | 0.50 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.40 | 0.36 |
