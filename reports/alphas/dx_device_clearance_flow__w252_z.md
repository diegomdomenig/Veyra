# dx_device_clearance_flow__w252_z

Device clearance flow: log(1 + 510(k) clearances + 5 x original PMAs over the last w sessions) minus log(1 + the mean over the 3 windows before); device makers only [w=252, z].

Family D, catalogue idea HC6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 4.24% / -3.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.03 | -0.05 | -0.00 | 0.01 | 0.04 | -0.02 | -0.03 | 0.02 | 0.02 | 0.01 | 0.03 | -0.02 | 0.00 | 0.01 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.04 | -0.71% | 0.62% | 4.9% |
| 2 | -0.19 | -0.02 | -0.76% | 0.44% | 3.5% |
| 5 | -0.15 | 0.01 | -0.61% | 0.39% | 3.1% |
| 10 | -0.10 | 0.06 | -0.39% | 0.36% | 2.8% |
| 20 | -0.03 | 0.11 | -0.13% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.26 | -0.26 | -0.28 | -0.28 | -0.24 | -0.25 | -0.31 | -0.27 | -0.24 | -0.24 | -0.17 | -0.18 | -0.20 | -0.25 | -0.26 | -0.21 | -0.25 | -0.28 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.19 | 0.87 | 0.72 |
| 2013 | 0.18 | -1.88 | -2.04 |
| 2014 | -1.58 | -1.31 | -1.46 |
| 2015 | -1.68 | -0.55 | -0.69 |
| 2016 | 1.12 | 1.94 | 1.79 |
| 2017 | 0.50 | -0.83 | -1.01 |
| 2018 | -0.81 | 0.19 | 0.06 |
| 2019 | 1.03 | 1.84 | 1.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
