# dx_svr_ex_retail__w10_z

Minus the 10-session mean of directional short volume: FINRA SVR residual after retail-buy facilitation (sub-penny retail buy/sell volume), TRF share and size [w=10, z].

Family D, catalogue idea S2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.02 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, best half-life | 1.15 |
| **Sharpe, net of 5 bps/side** | **0.65** |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.58 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 1.02% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.05 | 0.07 | -0.07 | -0.12 | 0.23 | -0.10 | 0.14 | 0.04 | -0.13 | 0.03 | -0.08 | 0.09 | 0.04 | 0.13 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 1.17 | -1.01% | 2.38% | 18.9% |
| 2 | -0.14 | 1.03 | -0.20% | 1.38% | 11.0% |
| 5 | 0.26 | 1.11 | 0.37% | 0.95% | 7.6% |
| 10 | 0.52 | 1.16 | 0.74% | 0.67% | 5.3% |
| 20 | 0.65 | 1.15 | 0.94% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.16 | 0.14 | 0.11 | 0.12 | 0.14 | 0.16 | 0.16 | 0.16 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 2.28 | 1.72 |
| 2013 | 0.64 | 1.25 | 0.60 |
| 2014 | 0.66 | 2.10 | 1.55 |
| 2015 | 0.34 | 1.93 | 1.39 |
| 2016 | 0.32 | 0.54 | 0.13 |
| 2017 | 0.23 | 2.26 | 1.78 |
| 2018 | -0.74 | -0.82 | -1.26 |
| 2019 | -0.25 | 0.33 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.36 | 0.31 |
