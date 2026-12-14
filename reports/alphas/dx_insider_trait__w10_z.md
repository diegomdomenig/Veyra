# dx_insider_trait__w10_z

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=10, z].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.76** |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year | -0.25% / -0.40% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.01 | 0.00 | 0.05 | -0.02 | 0.07 | -0.01 | 0.11 | 0.00 | -0.04 | -0.00 | -0.01 | 0.02 | 0.12 | 0.04 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.33 | -2.99% | 3.69% | 29.3% |
| 2 | -0.86 | 0.10 | -2.32% | 2.33% | 18.5% |
| 5 | -0.84 | -0.07 | -2.10% | 1.66% | 13.2% |
| 10 | -0.84 | -0.23 | -1.93% | 1.15% | 9.1% |
| 20 | -0.76 | -0.30 | -1.67% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.11 | -0.07 | -0.08 | -0.10 | -0.13 | -0.23 | -0.20 | -0.11 | -0.10 | -0.13 | -0.14 | -0.08 | -0.20 | -0.18 | -0.27 | -0.13 | -0.12 | -0.26 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | -0.36 | -0.92 |
| 2013 | -0.25 | -0.38 | -0.97 |
| 2014 | 0.09 | 1.01 | 0.53 |
| 2015 | 0.21 | 0.09 | -0.36 |
| 2016 | 0.21 | -0.47 | -0.87 |
| 2017 | -0.77 | -0.14 | -0.61 |
| 2018 | -0.31 | -0.26 | -0.64 |
| 2019 | -0.42 | -1.72 | -2.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.26 | -0.11 |
