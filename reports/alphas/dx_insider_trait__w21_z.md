# dx_insider_trait__w21_z

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=21, z].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.30 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 11.0% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year | 0.17% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | 0.00 | 0.02 | 0.05 | -0.01 | 0.08 | -0.02 | 0.10 | 0.04 | -0.01 | -0.00 | -0.03 | 0.03 | 0.08 | 0.03 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.19 | -1.95% | 2.10% | 16.7% |
| 2 | -0.63 | 0.15 | -1.33% | 1.39% | 11.0% |
| 5 | -0.70 | -0.04 | -1.42% | 1.09% | 8.6% |
| 10 | -0.77 | -0.22 | -1.51% | 0.84% | 6.6% |
| 20 | -0.68 | -0.23 | -1.29% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.17 | -0.14 | -0.16 | -0.21 | -0.15 | -0.08 | -0.10 | -0.11 | -0.07 | -0.11 | -0.09 | -0.04 | -0.05 | -0.04 | -0.08 | -0.02 | -0.07 | -0.12 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | 0.77 | -0.06 |
| 2013 | -0.20 | -0.18 | -1.22 |
| 2014 | 0.45 | 0.97 | 0.09 |
| 2015 | 0.66 | 0.19 | -0.63 |
| 2016 | 0.01 | 0.17 | -0.58 |
| 2017 | -0.41 | -0.20 | -1.13 |
| 2018 | -0.77 | 0.88 | 0.28 |
| 2019 | -0.88 | -1.37 | -2.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.39 | 0.04 |
