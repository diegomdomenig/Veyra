# dx_insider_trait

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=21, rank].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 11.2% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year | -0.02% / 0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.01 | 0.00 | 0.06 | -0.01 | 0.08 | -0.03 | 0.07 | 0.04 | -0.01 | -0.01 | -0.04 | 0.02 | 0.07 | 0.02 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.38 | -1.60% | 2.06% | 16.4% |
| 2 | -0.62 | 0.29 | -1.13% | 1.41% | 11.2% |
| 5 | -0.71 | 0.08 | -1.22% | 1.11% | 8.8% |
| 10 | -0.83 | -0.15 | -1.35% | 0.85% | 6.7% |
| 20 | -0.79 | -0.24 | -1.23% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.21 | -0.20 | -0.23 | -0.27 | -0.23 | -0.20 | -0.21 | -0.25 | -0.21 | -0.16 | -0.08 | -0.01 | -0.00 | 0.01 | -0.02 | -0.01 | -0.06 | -0.14 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | 1.17 | 0.22 |
| 2013 | -0.48 | -0.73 | -1.99 |
| 2014 | 0.03 | 0.66 | -0.32 |
| 2015 | 0.89 | 0.59 | -0.35 |
| 2016 | 0.33 | 0.88 | 0.08 |
| 2017 | -0.55 | -0.55 | -1.63 |
| 2018 | -0.82 | 0.38 | -0.35 |
| 2019 | -0.76 | -0.37 | -1.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.39 | 0.01 |
