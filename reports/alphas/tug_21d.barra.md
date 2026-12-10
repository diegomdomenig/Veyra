# tug_21d.barra

Share of the last 21 sessions with an overnight gain and intraday loss, minus the reverse.

Family A, catalogue idea A6; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.79** |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year | -0.05% / 0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | 0.17 | 0.02 | 0.01 | 0.06 | -0.12 | 0.03 | -0.09 | -0.02 | 0.05 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.90 | -2.63% | 3.55% | 28.2% |
| 2 | -1.03 | 0.45 | -1.34% | 1.68% | 13.4% |
| 5 | -0.89 | 0.25 | -1.17% | 1.26% | 10.0% |
| 10 | -0.81 | 0.14 | -1.09% | 1.03% | 8.2% |
| 20 | -0.79 | 0.01 | -1.08% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.08 | 0.04 | 0.02 | 0.01 | 0.00 | 0.05 | 0.06 | 0.03 | 0.01 | 0.04 | 0.03 | -0.00 | -0.02 | -0.02 | -0.07 | -0.10 | -0.09 | -0.11 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | 1.16 | 0.32 |
| 2013 | 0.51 | 2.88 | 1.96 |
| 2014 | 0.23 | -1.03 | -1.88 |
| 2015 | 0.06 | -0.20 | -0.99 |
| 2016 | -0.01 | -0.25 | -1.00 |
| 2017 | 0.41 | 0.17 | -0.73 |
| 2018 | -0.28 | -1.40 | -2.10 |
| 2019 | 0.55 | -0.49 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.06 | 0.17 |
