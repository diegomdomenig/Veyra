# rev_21d.barra

Minus the 21-session return (classic 1-month reversal).

Family A, catalogue idea A; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year | 0.53% / 0.69% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.23 | 0.10 | -0.06 | -0.03 | -0.23 | -0.16 | -0.08 | -0.16 | 0.12 | 0.13 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.79 | -2.93% | 4.43% | 35.2% |
| 2 | -0.31 | 0.76 | -0.69% | 2.12% | 16.8% |
| 5 | -0.16 | 0.69 | -0.35% | 1.60% | 12.7% |
| 10 | -0.14 | 0.59 | -0.31% | 1.36% | 10.8% |
| 20 | -0.11 | 0.54 | -0.24% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.17 | 0.08 | 0.05 | 0.05 | 0.01 | 0.05 | 0.02 | 0.01 | -0.00 | 0.01 | 0.00 | -0.06 | -0.16 | -0.12 | -0.27 | -0.27 | -0.25 | -0.25 | -0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 3.06 | 2.41 |
| 2013 | 0.25 | 1.05 | 0.31 |
| 2014 | 0.25 | -0.63 | -1.24 |
| 2015 | -0.62 | -0.66 | -1.32 |
| 2016 | 1.48 | 2.07 | 1.48 |
| 2017 | 0.14 | -0.28 | -0.98 |
| 2018 | -0.61 | -1.37 | -1.99 |
| 2019 | 0.95 | 1.07 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.12 | 0.31 |
