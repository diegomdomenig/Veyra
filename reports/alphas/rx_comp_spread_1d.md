# rx_comp_spread_1d

Named-competitor graph (10-K): mean residual return of i's named competitors minus i's own, today (reversion of the gap, 1 day).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0119 |
| IC information ratio, annualised | 3.06 |
| IC t-stat (Newey-West, 10 lags) | 7.16 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.97 |
| Sharpe, gross, best half-life | 0.89 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -1.84 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 26.7% |
| cost-model cost a year | 6.79% |
| long leg / short leg excess return a year | 2.71% / -0.43% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.21 | 0.02 | -0.07 | 0.00 | 0.12 | -0.34 | -0.40 | -0.11 | -0.15 | 0.08 | 0.16 | 0.10 | 0.16 | -0.06 | 0.32 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.23 | 1.97 | -12.47% | 16.92% | 134.3% |
| 2 | -2.28 | 1.71 | -5.25% | 8.96% | 71.1% |
| 5 | -1.16 | 1.54 | -2.76% | 6.16% | 48.9% |
| 10 | -0.69 | 1.27 | -1.68% | 4.54% | 36.0% |
| 20 | -0.51 | 0.89 | -1.32% | 3.36% | 26.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.19 | 0.03 | -0.04 | -0.02 | -0.10 | -0.07 | -0.11 | 0.10 | 0.21 | 0.09 | -0.08 | 0.14 | 0.10 | -0.14 | -0.20 | -0.02 | 0.02 | 0.15 | 0.04 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.58 | 2.40 | 0.99 |
| 2013 | 1.64 | 1.16 | -0.53 |
| 2014 | 1.69 | 0.41 | -1.00 |
| 2015 | 1.79 | -1.23 | -2.53 |
| 2016 | 1.14 | 2.50 | 1.12 |
| 2017 | 1.10 | 1.45 | -0.14 |
| 2018 | 0.63 | -0.67 | -1.89 |
| 2019 | 0.95 | 1.22 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 1.49 | 1.37 |
