# dx_jev_mat_reversal__k2.0_z

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=2.0, z].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0181 / 3.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 13.9% |
| cost-model cost a year | 2.96% |
| long leg / short leg excess return a year | 0.27% / 0.63% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.14 | 0.05 | -0.04 | -0.01 | 0.05 | 0.08 | -0.31 | 0.04 | 0.01 | -0.01 | 0.01 | 0.03 | 0.03 | 0.06 | 0.12 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.97 | -0.01 | -22.05% | 21.77% | 172.8% |
| 2 | -3.02 | 0.02 | -8.07% | 7.88% | 62.5% |
| 5 | -1.77 | 0.22 | -3.92% | 4.17% | 33.1% |
| 10 | -1.05 | 0.37 | -2.12% | 2.62% | 20.8% |
| 20 | -0.57 | 0.46 | -1.10% | 1.75% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | 0.01 | -0.22 | -0.10 | 0.02 | 0.02 | 0.17 | 0.00 | 0.09 | -0.00 | -0.02 | -0.33 | -0.11 | 0.21 | 0.09 | 0.23 | 0.12 | 0.11 | 0.03 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.18 | -0.25 | -1.49 |
| 2013 | 0.31 | 1.12 | -0.24 |
| 2014 | 0.08 | 0.01 | -0.92 |
| 2015 | 0.01 | 0.04 | -0.92 |
| 2016 | -0.18 | 0.26 | -0.64 |
| 2017 | -0.54 | 1.10 | -0.01 |
| 2018 | 0.36 | 1.00 | -0.30 |
| 2019 | -0.29 | 0.75 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.26 | -0.04 |
