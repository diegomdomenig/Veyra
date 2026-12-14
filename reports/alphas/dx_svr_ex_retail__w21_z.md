# dx_svr_ex_retail__w21_z

Minus the 21-session mean of directional short volume: FINRA SVR residual after retail-buy facilitation (sub-penny retail buy/sell volume), TRF share and size [w=21, z].

Family D, catalogue idea S2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, best half-life | 1.07 |
| **Sharpe, net of 5 bps/side** | **0.62** |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.93% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.06 | 0.07 | -0.06 | -0.12 | 0.23 | -0.10 | 0.14 | 0.04 | -0.13 | 0.03 | -0.08 | 0.09 | 0.04 | 0.13 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 1.22 | 0.13% | 1.35% | 10.7% |
| 2 | 0.41 | 1.18 | 0.58% | 0.83% | 6.6% |
| 5 | 0.54 | 1.17 | 0.77% | 0.64% | 5.1% |
| 10 | 0.60 | 1.13 | 0.85% | 0.50% | 4.0% |
| 20 | 0.62 | 1.07 | 0.89% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.18 | 0.18 | 0.19 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.20 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 1.95 | 1.45 |
| 2013 | 0.57 | 0.92 | 0.36 |
| 2014 | 0.71 | 1.97 | 1.48 |
| 2015 | 0.27 | 1.89 | 1.42 |
| 2016 | 0.31 | 0.57 | 0.21 |
| 2017 | 0.19 | 2.28 | 1.85 |
| 2018 | -0.63 | -0.77 | -1.16 |
| 2019 | -0.19 | 0.28 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.33 | 0.36 |
