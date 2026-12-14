# dx_employee_exercise

Option exercises: minus last quarter's option-exercise proceeds z-scored against the firm's previous q quarters (missing = 0 where CFO is reported), rank residualised on the 126-session return [q=12, rank].

Family D, catalogue idea CA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.67% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 53% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.12 | 0.08 | -0.03 | -0.11 | -0.42 | 0.06 | -0.31 | 0.06 | 0.11 | 0.19 | 0.20 | 0.20 | -0.14 | 0.25 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.13 | -1.20% | 0.71% | 5.6% |
| 2 | -0.58 | -0.16 | -1.00% | 0.48% | 3.8% |
| 5 | -0.50 | -0.12 | -0.87% | 0.42% | 3.4% |
| 10 | -0.39 | -0.02 | -0.68% | 0.39% | 3.1% |
| 20 | -0.23 | 0.11 | -0.41% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.14 | -0.14 | -0.14 | -0.13 | -0.12 | -0.11 | -0.11 | -0.10 | -0.10 | -0.08 | -0.09 | -0.08 | -0.08 | -0.06 | -0.06 | -0.03 | -0.01 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.27 | -0.89 | -1.25 |
| 2013 | -0.16 | -0.13 | -0.54 |
| 2014 | 0.31 | 0.52 | 0.10 |
| 2015 | -0.25 | 0.15 | -0.13 |
| 2016 | 0.33 | 1.08 | 0.82 |
| 2017 | -0.48 | 0.54 | 0.18 |
| 2018 | -0.47 | 0.09 | -0.25 |
| 2019 | -0.05 | -0.87 | -1.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.05 | -0.22 |
