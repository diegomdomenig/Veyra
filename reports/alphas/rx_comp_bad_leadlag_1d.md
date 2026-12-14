# rx_comp_bad_leadlag_1d

Named-competitor graph (10-K): today's mean of min(residual return, 0) of i's named competitors (bad-news contagion, 1 day).

Family B, catalogue idea B14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 11.0% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year | 1.62% / -0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.18 | 0.18 | -0.01 | -0.15 | 0.08 | 0.12 | 0.05 | 0.11 | 0.02 | -0.02 | 0.10 | 0.05 | 0.03 | 0.11 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.97 | 1.40 | -13.37% | 16.25% | 129.0% |
| 2 | -2.89 | 0.71 | -5.87% | 7.07% | 56.1% |
| 5 | -1.61 | 0.50 | -3.20% | 3.94% | 31.3% |
| 10 | -0.88 | 0.46 | -1.70% | 2.34% | 18.6% |
| 20 | -0.37 | 0.49 | -0.70% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | -0.06 | -0.19 | -0.23 | 0.18 | -0.19 | -0.02 | 0.11 | 0.07 | 0.15 | 0.05 | 0.07 | 0.21 | -0.08 | 0.10 | 0.22 | 0.18 | 0.07 | 0.10 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 0.21 | -0.67 |
| 2013 | 1.28 | 0.06 | -1.04 |
| 2014 | 0.91 | -0.23 | -1.17 |
| 2015 | -0.16 | 1.02 | 0.16 |
| 2016 | 0.73 | 1.13 | 0.39 |
| 2017 | 0.72 | 0.77 | -0.13 |
| 2018 | -0.40 | 0.04 | -0.70 |
| 2019 | 0.44 | 0.81 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.36 | 0.24 |
