# rx_comp_sym_mom_12_1

Named-competitor graph, both directions (10-K): mean residual return of i's competitors over 12 months skipping the last month (slow propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.23 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, best half-life | 1.04 |
| **Sharpe, net of 5 bps/side** | **0.71** |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.67 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 1.85% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | 0.16 | -0.05 | -0.00 | 0.02 | 0.59 | 0.00 | 0.21 | 0.01 | -0.17 | -0.23 | -0.24 | -0.19 | 0.14 | 0.40 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 1.11 | 0.95% | 1.13% | 9.0% |
| 2 | 0.70 | 1.09 | 1.36% | 0.50% | 4.0% |
| 5 | 0.71 | 1.04 | 1.39% | 0.38% | 3.0% |
| 10 | 0.69 | 0.98 | 1.35% | 0.32% | 2.6% |
| 20 | 0.64 | 0.91 | 1.26% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.56 | 0.53 | 0.54 | 0.54 | 0.56 | 0.55 | 0.54 | 0.51 | 0.53 | 0.52 | 0.51 | 0.52 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 0.57 | 0.14 |
| 2013 | 0.28 | 1.81 | 1.47 |
| 2014 | 0.59 | 1.29 | 0.95 |
| 2015 | 1.15 | 1.30 | 1.08 |
| 2016 | 0.34 | 0.12 | -0.25 |
| 2017 | 1.02 | 2.31 | 1.96 |
| 2018 | 0.27 | 0.55 | 0.21 |
| 2019 | 0.21 | 0.23 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.62 | 0.54 |
