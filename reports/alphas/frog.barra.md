# frog.barra

12-1 momentum, favouring paths of many small moves (frog in the pan).

Family C, catalogue idea C8; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.30% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | 0.03 | 0.07 | -0.05 | -0.22 | -0.04 | -0.18 | 0.02 | 0.00 | 0.10 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.55 | -0.01 | -2.29% | 2.02% | 16.1% |
| 2 | -0.83 | -0.02 | -1.24% | 0.96% | 7.6% |
| 5 | -0.73 | -0.09 | -1.10% | 0.72% | 5.7% |
| 10 | -0.69 | -0.12 | -1.05% | 0.62% | 4.9% |
| 20 | -0.65 | -0.12 | -1.00% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.40 | 0.36 | 0.35 | 0.32 | 0.30 | 0.30 | 0.33 | 0.31 | 0.26 | 0.24 | 0.27 | 0.29 | 0.25 | 0.26 | 0.27 | 0.28 | 0.27 | 0.27 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.38 | -0.92 |
| 2013 | 0.09 | -2.44 | -3.04 |
| 2014 | 0.36 | -0.29 | -0.89 |
| 2015 | 0.42 | -0.60 | -1.09 |
| 2016 | -0.12 | 0.92 | 0.42 |
| 2017 | 0.89 | 1.52 | 0.93 |
| 2018 | 0.74 | 0.97 | 0.47 |
| 2019 | 0.32 | -0.96 | -1.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.36 | 0.63 |
