# dx_insider_trait__w42_z

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=42, z].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.09% / -0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.04 | 0.01 | 0.03 | 0.00 | 0.08 | -0.00 | 0.14 | -0.01 | -0.05 | -0.03 | -0.02 | -0.00 | 0.09 | 0.04 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.34 | -2.13% | 1.22% | 9.7% |
| 2 | -0.98 | -0.42 | -1.90% | 0.84% | 6.7% |
| 5 | -0.87 | -0.40 | -1.72% | 0.68% | 5.4% |
| 10 | -0.72 | -0.30 | -1.41% | 0.57% | 4.5% |
| 20 | -0.51 | -0.14 | -0.98% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | 0.03 | 0.01 | -0.01 | 0.00 | -0.02 | -0.08 | -0.05 | -0.03 | -0.03 | -0.02 | -0.04 | -0.05 | -0.08 | -0.09 | -0.05 | -0.02 | -0.06 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | -1.19 | -1.59 |
| 2013 | 0.05 | -0.66 | -1.10 |
| 2014 | 0.56 | 1.76 | 1.33 |
| 2015 | 0.85 | 0.07 | -0.31 |
| 2016 | 0.01 | -0.34 | -0.67 |
| 2017 | -0.03 | 0.62 | 0.22 |
| 2018 | -0.57 | 0.23 | -0.09 |
| 2019 | -0.40 | -1.30 | -1.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.10 | 0.24 |
