# dx_ea_overdue__k8_z

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=8, z].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year | 0.20% / 1.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 30% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.05 | 0.01 | -0.01 | -0.02 | 0.09 | -0.01 | 0.04 | 0.06 | 0.04 | -0.03 | 0.01 | -0.04 | -0.07 | 0.03 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.24 | -1.03% | 1.62% | 12.9% |
| 2 | -0.08 | 0.24 | -0.29% | 0.93% | 7.4% |
| 5 | 0.11 | 0.40 | 0.36% | 0.68% | 5.4% |
| 10 | 0.09 | 0.37 | 0.27% | 0.53% | 4.2% |
| 20 | -0.01 | 0.26 | -0.02% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.08 | -0.01 | 0.37 | 0.51 | 0.36 | 0.08 | 0.13 | -0.11 | 0.22 | 0.13 | 0.23 | 0.25 | -0.02 | 0.14 | 0.01 | -0.19 | -0.26 | 0.32 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | 0.51 | 0.26 |
| 2013 | -1.06 | -0.81 | -1.23 |
| 2014 | -0.31 | 1.67 | 1.31 |
| 2015 | 0.75 | 1.10 | 0.72 |
| 2016 | -0.71 | 0.55 | 0.32 |
| 2017 | 0.62 | -0.64 | -0.89 |
| 2018 | 0.94 | 0.18 | -0.08 |
| 2019 | 1.81 | 0.49 | 0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.20 | -0.22 |
