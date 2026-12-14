# dx_vshape_overhang__w252_z

V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss overhang (cost basis at past VWAPs) [window=252, z].

Family D, catalogue idea P2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year | 2.96% / -1.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 14% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | 0.10 | 0.01 | 0.03 | -0.11 | 0.38 | 0.03 | 0.10 | 0.16 | -0.09 | -0.04 | -0.11 | -0.07 | 0.04 | 0.21 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.24 | -3.11% | 1.38% | 10.9% |
| 2 | -0.34 | -0.13 | -2.05% | 1.01% | 8.0% |
| 5 | -0.18 | -0.01 | -1.10% | 0.76% | 6.0% |
| 10 | -0.03 | 0.11 | -0.21% | 0.62% | 4.9% |
| 20 | 0.12 | 0.25 | 0.75% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.27 | 0.27 | 0.27 | 0.28 | 0.30 | 0.31 | 0.30 | 0.33 | 0.39 | 0.38 | 0.43 | 0.37 | 0.46 | 0.44 | 0.37 | 0.40 | 0.33 | 0.28 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.32 | -0.41 |
| 2013 | 0.35 | 0.14 | 0.02 |
| 2014 | 0.26 | 0.40 | 0.25 |
| 2015 | 0.60 | 0.10 | -0.06 |
| 2016 | -0.34 | 0.28 | 0.12 |
| 2017 | 0.08 | 1.05 | 0.88 |
| 2018 | 1.15 | 0.97 | 0.83 |
| 2019 | 0.46 | 0.17 | 0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.69 | 0.60 |
