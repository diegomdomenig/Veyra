# dx_vshape_overhang__w630_z

V-shaped disposition: turnover-weighted unrealised gain overhang minus 0.2 x loss overhang (cost basis at past VWAPs) [window=630, z].

Family D, catalogue idea P2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **0.14** |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | 2.82% / -1.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.10 | 0.02 | 0.02 | -0.15 | 0.36 | 0.01 | 0.10 | 0.17 | -0.08 | -0.02 | -0.10 | -0.03 | 0.02 | 0.20 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.18 | -2.62% | 1.26% | 10.0% |
| 2 | -0.26 | -0.07 | -1.57% | 0.92% | 7.3% |
| 5 | -0.09 | 0.06 | -0.57% | 0.70% | 5.5% |
| 10 | 0.04 | 0.18 | 0.23% | 0.57% | 4.5% |
| 20 | 0.14 | 0.27 | 0.85% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.33 | 0.37 | 0.38 | 0.39 | 0.41 | 0.42 | 0.43 | 0.47 | 0.49 | 0.51 | 0.57 | 0.50 | 0.53 | 0.51 | 0.43 | 0.42 | 0.39 | 0.35 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.04 | -0.13 |
| 2013 | 0.34 | 0.21 | 0.10 |
| 2014 | 0.07 | 0.07 | -0.07 |
| 2015 | 0.66 | 0.39 | 0.24 |
| 2016 | -0.27 | 0.23 | 0.08 |
| 2017 | 0.04 | 0.88 | 0.72 |
| 2018 | 1.34 | 0.97 | 0.82 |
| 2019 | 0.62 | -0.01 | -0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.70 | 0.53 |
