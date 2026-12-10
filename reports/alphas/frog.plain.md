# frog.plain

12-1 momentum, favouring paths of many small moves (frog in the pan).

Family C, catalogue idea C8; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.02 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.69% / 0.36% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.29 | 0.03 | 0.15 | -0.02 | 0.86 | 0.06 | 0.34 | 0.14 | -0.28 | 0.82 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.41 | -0.36% | 1.52% | 12.1% |
| 2 | 0.09 | 0.35 | 0.31% | 0.68% | 5.4% |
| 5 | 0.11 | 0.32 | 0.40% | 0.47% | 3.8% |
| 10 | 0.12 | 0.29 | 0.42% | 0.37% | 3.0% |
| 20 | 0.11 | 0.27 | 0.40% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 1.02 | 0.95 | 0.94 | 0.93 | 0.93 | 0.92 | 0.94 | 0.91 | 0.89 | 0.87 | 0.90 | 0.92 | 0.88 | 0.90 | 0.90 | 0.90 | 0.90 | 0.90 | 0.87 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.15 | 0.31 | 0.10 |
| 2013 | 0.99 | 0.63 | 0.36 |
| 2014 | 1.02 | 0.53 | 0.31 |
| 2015 | 1.89 | 1.12 | 0.94 |
| 2016 | -0.53 | -1.07 | -1.23 |
| 2017 | 1.49 | 1.19 | 0.99 |
| 2018 | 1.44 | 0.50 | 0.34 |
| 2019 | 0.77 | -0.04 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 1.13 | 1.12 |
