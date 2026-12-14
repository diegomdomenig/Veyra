# dx_insider_trait__w10_z

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=10, z].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.44% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year | -0.23% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.01 | 0.00 | 0.07 | -0.01 | 0.09 | -0.00 | 0.13 | 0.00 | -0.03 | -0.01 | -0.03 | 0.03 | 0.12 | 0.04 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.45 | -3.05% | 3.90% | 31.0% |
| 2 | -0.86 | 0.32 | -1.92% | 2.40% | 19.0% |
| 5 | -0.85 | 0.09 | -1.76% | 1.70% | 13.5% |
| 10 | -0.85 | -0.11 | -1.64% | 1.17% | 9.3% |
| 20 | -0.77 | -0.22 | -1.44% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.02 | -0.07 | -0.15 | -0.24 | -0.15 | -0.33 | -0.28 | -0.16 | -0.20 | -0.20 | -0.17 | -0.15 | -0.21 | -0.17 | -0.22 | 0.00 | -0.05 | -0.22 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -0.50 | -1.11 |
| 2013 | -0.18 | -0.58 | -1.26 |
| 2014 | 0.30 | 1.43 | 0.83 |
| 2015 | 0.31 | 0.04 | -0.47 |
| 2016 | 0.25 | -0.21 | -0.72 |
| 2017 | -0.58 | -0.14 | -0.71 |
| 2018 | -0.29 | -0.42 | -0.90 |
| 2019 | -0.43 | -1.23 | -1.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.10 | -0.05 |
