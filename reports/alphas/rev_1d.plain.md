# rev_1d.plain

Minus today's return (baseline daily reversal).

Family A, catalogue idea A; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 28.6% |
| cost-model cost a year | 5.99% |
| long leg / short leg excess return a year | 1.22% / 0.89% |
| beta to the equal-weighted market | 0.11 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.49 | 0.22 | -0.10 | -0.01 | -0.43 | -0.54 | -0.20 | -0.16 | 0.14 | 0.59 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.82 | 0.57 | -15.43% | 17.02% | 135.1% |
| 2 | -1.98 | 1.02 | -6.82% | 10.08% | 80.0% |
| 5 | -0.95 | 1.03 | -3.41% | 6.87% | 54.5% |
| 10 | -0.53 | 0.84 | -2.05% | 5.00% | 39.7% |
| 20 | -0.42 | 0.50 | -1.75% | 3.61% | 28.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.27 | 0.09 | 0.19 | -0.09 | -0.09 | 0.06 | 0.09 | 0.00 | -0.19 | 0.05 | 0.20 | 0.13 | 0.16 | -0.20 | -0.35 | 0.01 | 0.07 | -0.05 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | 1.69 | 0.65 |
| 2013 | 0.62 | 1.35 | 0.02 |
| 2014 | 1.22 | -0.34 | -1.17 |
| 2015 | 1.30 | -0.66 | -1.37 |
| 2016 | 1.15 | 0.91 | 0.17 |
| 2017 | 0.97 | 0.77 | -0.49 |
| 2018 | 1.08 | 0.12 | -0.87 |
| 2019 | 1.08 | 1.05 | 0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 1.05 | 1.37 |
