# dx_insider_trait__w21_z

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=21, z].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 10.9% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year | 0.31% / -0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.00 | 0.02 | 0.03 | -0.02 | 0.07 | -0.02 | 0.09 | 0.03 | -0.02 | 0.01 | -0.03 | 0.03 | 0.10 | 0.03 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.08 | -2.15% | 2.11% | 16.7% |
| 2 | -0.64 | 0.01 | -1.59% | 1.37% | 10.9% |
| 5 | -0.70 | -0.15 | -1.67% | 1.07% | 8.5% |
| 10 | -0.75 | -0.27 | -1.69% | 0.82% | 6.5% |
| 20 | -0.65 | -0.26 | -1.41% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.08 | -0.02 | -0.02 | -0.11 | -0.05 | -0.02 | -0.06 | -0.05 | -0.03 | 0.00 | 0.02 | 0.09 | 0.11 | 0.11 | 0.06 | 0.10 | 0.04 | -0.03 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | 0.89 | 0.14 |
| 2013 | -0.14 | 0.12 | -0.80 |
| 2014 | 0.51 | 0.60 | -0.10 |
| 2015 | 0.60 | 0.46 | -0.20 |
| 2016 | 0.09 | -0.28 | -0.94 |
| 2017 | -0.40 | -0.25 | -1.03 |
| 2018 | -0.39 | 0.52 | 0.04 |
| 2019 | -0.95 | -1.79 | -2.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.31 | 0.08 |
