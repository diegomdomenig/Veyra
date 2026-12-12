# rx_sim_risk_leadlag

10-K risk-factor-text peers (top 10): peer residual return of the day (propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **-0.67** |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.66% |
| daily turnover | 27.0% |
| cost-model cost a year | 5.27% |
| long leg / short leg excess return a year | 1.26% / 0.76% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | 0.01 | 0.05 | 0.05 | -0.05 | 0.29 | 0.35 | 0.10 | 0.04 | -0.09 | -0.13 | -0.12 | -0.11 | 0.10 | 0.23 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.29 | 0.97 | -15.25% | 17.36% | 137.8% |
| 2 | -3.06 | 1.14 | -7.32% | 9.79% | 77.7% |
| 5 | -1.96 | 0.89 | -4.73% | 6.61% | 52.5% |
| 10 | -1.31 | 0.77 | -3.16% | 4.78% | 38.0% |
| 20 | -0.67 | 0.82 | -1.66% | 3.41% | 27.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.32 | -0.12 | -0.09 | 0.10 | -0.14 | 0.03 | -0.15 | 0.01 | 0.18 | -0.07 | -0.07 | 0.06 | -0.14 | 0.22 | 0.13 | 0.05 | -0.03 | 0.11 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | 1.61 | -0.36 |
| 2013 | 1.03 | 0.37 | -1.81 |
| 2014 | 0.18 | 1.70 | 0.33 |
| 2015 | -0.61 | 0.79 | -0.40 |
| 2016 | -0.26 | 0.72 | -0.52 |
| 2017 | 0.26 | 0.63 | -0.86 |
| 2018 | 0.45 | 1.23 | -0.31 |
| 2019 | 0.38 | -0.46 | -2.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.06 | 0.04 |
