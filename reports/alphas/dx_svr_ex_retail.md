# dx_svr_ex_retail

Minus the 10-session mean of directional short volume: FINRA SVR residual after retail-buy facilitation (sub-penny retail buy/sell volume), TRF share and size [w=10, rank].

Family D, catalogue idea S2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, best half-life | 1.23 |
| **Sharpe, net of 5 bps/side** | **0.71** |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.64 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 1.04% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.03 | 0.07 | -0.06 | -0.13 | 0.23 | -0.10 | 0.14 | 0.05 | -0.13 | 0.03 | -0.07 | 0.09 | 0.04 | 0.13 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 1.17 | -0.96% | 2.23% | 17.7% |
| 2 | -0.12 | 1.07 | -0.16% | 1.32% | 10.4% |
| 5 | 0.31 | 1.18 | 0.41% | 0.93% | 7.4% |
| 10 | 0.57 | 1.24 | 0.79% | 0.66% | 5.3% |
| 20 | 0.71 | 1.23 | 0.99% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.15 | 0.14 | 0.10 | 0.12 | 0.14 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.18 | 0.17 | 0.19 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 2.32 | 1.74 |
| 2013 | 0.64 | 1.45 | 0.77 |
| 2014 | 0.64 | 2.24 | 1.67 |
| 2015 | 0.30 | 1.93 | 1.39 |
| 2016 | 0.33 | 0.58 | 0.16 |
| 2017 | 0.25 | 2.37 | 1.87 |
| 2018 | -0.73 | -0.84 | -1.29 |
| 2019 | -0.22 | 0.45 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.36 | 0.30 |
