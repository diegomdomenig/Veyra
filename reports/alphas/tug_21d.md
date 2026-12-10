# tug_21d

Share of the last 21 sessions with an overnight gain and intraday loss, minus the reverse.

Family A, catalogue idea A6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | 0.39% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.17 | 0.16 | 0.01 | 0.02 | 0.02 | -0.19 | 0.04 | -0.11 | -0.03 | 0.07 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 1.18 | -2.03% | 3.46% | 27.5% |
| 2 | -0.49 | 0.81 | -0.70% | 1.62% | 12.8% |
| 5 | -0.42 | 0.56 | -0.61% | 1.18% | 9.3% |
| 10 | -0.45 | 0.35 | -0.66% | 0.93% | 7.4% |
| 20 | -0.53 | 0.12 | -0.80% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.16 | 0.14 | 0.12 | 0.11 | 0.09 | 0.11 | 0.11 | 0.08 | 0.04 | 0.07 | 0.05 | 0.02 | -0.00 | -0.00 | -0.04 | -0.05 | -0.07 | -0.11 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 1.00 | 0.05 |
| 2013 | 0.56 | 3.23 | 2.01 |
| 2014 | 0.27 | -1.60 | -2.61 |
| 2015 | 0.27 | 1.17 | 0.22 |
| 2016 | 0.02 | -0.25 | -1.11 |
| 2017 | 0.52 | 0.85 | -0.32 |
| 2018 | -0.16 | -0.76 | -1.69 |
| 2019 | 0.71 | 1.46 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.15 | 0.30 |
