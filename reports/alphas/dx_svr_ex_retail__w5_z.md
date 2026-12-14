# dx_svr_ex_retail__w5_z

Minus the 5-session mean of directional short volume: FINRA SVR residual after retail-buy facilitation (sub-penny retail buy/sell volume), TRF share and size [w=5, z].

Family D, catalogue idea S2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, best half-life | 1.16 |
| **Sharpe, net of 5 bps/side** | **0.60** |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | 1.04% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.05 | 0.07 | -0.07 | -0.11 | 0.24 | -0.11 | 0.14 | 0.04 | -0.13 | 0.03 | -0.08 | 0.10 | 0.04 | 0.14 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 1.40 | -2.37% | 4.02% | 31.9% |
| 2 | -0.62 | 1.08 | -0.86% | 2.11% | 16.8% |
| 5 | 0.01 | 1.11 | 0.01% | 1.30% | 10.3% |
| 10 | 0.39 | 1.16 | 0.56% | 0.86% | 6.8% |
| 20 | 0.60 | 1.16 | 0.87% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.14 | 0.11 | 0.06 | 0.07 | 0.10 | 0.13 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.13 | 0.17 | 0.19 | 0.18 | 0.18 | 0.18 | 0.14 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 2.29 | 1.66 |
| 2013 | 0.68 | 1.31 | 0.56 |
| 2014 | 0.74 | 2.12 | 1.49 |
| 2015 | 0.41 | 1.91 | 1.31 |
| 2016 | 0.36 | 0.62 | 0.17 |
| 2017 | 0.37 | 2.26 | 1.72 |
| 2018 | -0.60 | -0.81 | -1.29 |
| 2019 | -0.29 | 0.18 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.42 | 0.24 |
