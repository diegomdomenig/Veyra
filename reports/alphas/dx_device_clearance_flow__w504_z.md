# dx_device_clearance_flow__w504_z

Device clearance flow: log(1 + 510(k) clearances + 5 x original PMAs over the last w sessions) minus log(1 + the mean over the 3 windows before); device makers only [w=504, z].

Family D, catalogue idea HC6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 3.19% / -1.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 7% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.04 | 0.05 | -0.04 | -0.03 | 0.04 | -0.01 | -0.04 | -0.04 | 0.01 | 0.08 | 0.04 | -0.01 | 0.04 | -0.06 | 0.02 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.25 | 0.25% | 0.48% | 3.8% |
| 2 | 0.22 | 0.40 | 0.78% | 0.36% | 2.8% |
| 5 | 0.20 | 0.37 | 0.71% | 0.33% | 2.6% |
| 10 | 0.16 | 0.32 | 0.55% | 0.31% | 2.5% |
| 20 | 0.09 | 0.25 | 0.31% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.17 | 0.16 | 0.14 | 0.12 | 0.12 | 0.12 | 0.09 | 0.09 | 0.05 | 0.04 | 0.02 | 0.00 | -0.04 | -0.06 | -0.05 | -0.00 | -0.00 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 2.04 | 1.88 |
| 2013 | -1.08 | -3.00 | -3.20 |
| 2014 | 0.13 | -0.18 | -0.37 |
| 2015 | -0.07 | 0.12 | -0.05 |
| 2016 | 1.12 | 1.96 | 1.79 |
| 2017 | 0.65 | 0.67 | 0.49 |
| 2018 | 0.43 | 0.38 | 0.23 |
| 2019 | -0.20 | 0.21 | 0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
