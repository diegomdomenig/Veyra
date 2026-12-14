# dx_svr_ex_retail__w21_rank

Minus the 21-session mean of directional short volume: FINRA SVR residual after retail-buy facilitation (sub-penny retail buy/sell volume), TRF share and size [w=21, rank].

Family D, catalogue idea S2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, best half-life | 1.15 |
| **Sharpe, net of 5 bps/side** | **0.69** |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.63 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.97% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.04 | 0.07 | -0.06 | -0.13 | 0.23 | -0.09 | 0.13 | 0.04 | -0.13 | 0.03 | -0.07 | 0.09 | 0.04 | 0.13 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 1.29 | 0.20% | 1.27% | 10.1% |
| 2 | 0.48 | 1.26 | 0.63% | 0.79% | 6.3% |
| 5 | 0.61 | 1.26 | 0.81% | 0.62% | 4.9% |
| 10 | 0.67 | 1.22 | 0.90% | 0.49% | 3.9% |
| 20 | 0.69 | 1.15 | 0.95% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.19 | 0.17 | 0.17 | 0.17 | 0.18 | 0.20 | 0.20 | 0.20 | 0.20 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 | 0.20 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 2.08 | 1.56 |
| 2013 | 0.54 | 1.03 | 0.45 |
| 2014 | 0.72 | 2.15 | 1.65 |
| 2015 | 0.24 | 1.89 | 1.41 |
| 2016 | 0.31 | 0.64 | 0.27 |
| 2017 | 0.21 | 2.42 | 1.96 |
| 2018 | -0.65 | -0.80 | -1.21 |
| 2019 | -0.17 | 0.38 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.32 | 0.35 |
