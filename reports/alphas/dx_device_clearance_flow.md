# dx_device_clearance_flow

Device clearance flow: log(1 + 510(k) clearances + 5 x original PMAs over the last w sessions) minus log(1 + the mean over the 3 windows before); device makers only [w=252, rank].

Family D, catalogue idea HC6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 3.58% / -3.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.02 | -0.04 | -0.00 | 0.01 | 0.02 | -0.03 | -0.03 | 0.03 | 0.03 | 0.03 | 0.03 | -0.00 | 0.01 | 0.01 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.08 | -1.24% | 0.66% | 5.2% |
| 2 | -0.39 | -0.20 | -1.44% | 0.44% | 3.5% |
| 5 | -0.35 | -0.18 | -1.31% | 0.38% | 3.0% |
| 10 | -0.30 | -0.14 | -1.10% | 0.35% | 2.8% |
| 20 | -0.23 | -0.07 | -0.86% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.18 | -0.22 | -0.24 | -0.27 | -0.27 | -0.26 | -0.38 | -0.29 | -0.25 | -0.22 | -0.20 | -0.17 | -0.21 | -0.24 | -0.26 | -0.22 | -0.18 | -0.24 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | 0.98 | 0.82 |
| 2013 | 0.24 | -2.10 | -2.26 |
| 2014 | -1.65 | -1.63 | -1.78 |
| 2015 | -1.64 | -1.18 | -1.34 |
| 2016 | 1.08 | 2.01 | 1.86 |
| 2017 | 0.52 | -0.55 | -0.73 |
| 2018 | -0.39 | -0.02 | -0.16 |
| 2019 | 0.98 | 1.62 | 1.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
