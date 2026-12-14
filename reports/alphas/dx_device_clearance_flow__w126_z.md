# dx_device_clearance_flow__w126_z

Device clearance flow: log(1 + 510(k) clearances + 5 x original PMAs over the last w sessions) minus log(1 + the mean over the 3 windows before); device makers only [w=126, z].

Family D, catalogue idea HC6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 7.3% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year | 5.30% / -3.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 5% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.05 | -0.04 | 0.01 | 0.02 | 0.02 | 0.04 | 0.01 | 0.01 | -0.03 | 0.03 | 0.01 | -0.01 | 0.07 | 0.01 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.38 | 0.54% | 0.92% | 7.3% |
| 2 | 0.03 | 0.23 | 0.15% | 0.57% | 4.5% |
| 5 | 0.08 | 0.25 | 0.34% | 0.48% | 3.8% |
| 10 | 0.10 | 0.26 | 0.43% | 0.43% | 3.4% |
| 20 | 0.12 | 0.27 | 0.52% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.26 | -0.40 | -0.41 | -0.37 | -0.18 | -0.26 | -0.22 | -0.14 | -0.14 | -0.05 | -0.20 | -0.19 | -0.05 | 0.04 | -0.05 | -0.05 | -0.08 | -0.07 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.15 | -0.43 |
| 2013 | nan | -0.26 | -0.57 |
| 2014 | -1.83 | 0.35 | 0.08 |
| 2015 | -1.66 | 0.93 | 0.69 |
| 2016 | -3.25 | -0.59 | -0.86 |
| 2017 | 0.32 | 0.02 | -0.24 |
| 2018 | -1.09 | -0.37 | -0.61 |
| 2019 | 1.86 | 2.58 | 2.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
