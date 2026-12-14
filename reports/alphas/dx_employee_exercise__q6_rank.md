# dx_employee_exercise__q6_rank

Option exercises: minus last quarter's option-exercise proceeds z-scored against the firm's previous q quarters (missing = 0 where CFO is reported), rank residualised on the 126-session return [q=6, rank].

Family D, catalogue idea CA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.89% / -0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 50% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.08 | 0.08 | -0.01 | -0.07 | -0.35 | 0.05 | -0.15 | 0.05 | 0.05 | 0.12 | 0.13 | 0.10 | -0.07 | 0.15 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.16 | -1.32% | 0.79% | 6.3% |
| 2 | -0.63 | -0.15 | -1.02% | 0.52% | 4.2% |
| 5 | -0.50 | -0.07 | -0.83% | 0.46% | 3.7% |
| 10 | -0.31 | 0.10 | -0.51% | 0.42% | 3.3% |
| 20 | -0.04 | 0.33 | -0.07% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.17 | -0.15 | -0.15 | -0.16 | -0.15 | -0.14 | -0.14 | -0.13 | -0.13 | -0.12 | -0.10 | -0.11 | -0.09 | -0.08 | -0.06 | -0.05 | -0.02 | 0.01 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | -1.32 | -1.68 |
| 2013 | -0.18 | -0.16 | -0.61 |
| 2014 | 0.26 | 0.44 | -0.01 |
| 2015 | -0.12 | 0.80 | 0.47 |
| 2016 | 0.11 | 1.04 | 0.69 |
| 2017 | -0.31 | 1.08 | 0.71 |
| 2018 | -0.49 | 0.41 | 0.03 |
| 2019 | -0.01 | 0.22 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.04 | -0.37 |
