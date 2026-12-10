# mom_ind_12_1.plain

Industry 12-1 month return (equal-weighted members).

Family C, catalogue idea C3; neutralisation: market; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.59 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.58% / 0.74% |
| beta to the equal-weighted market | -0.08 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.35 | 0.03 | 0.09 | 0.03 | 0.72 | 0.08 | 0.35 | 0.06 | -0.24 | 0.60 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.29 | 0.02% | 1.24% | 9.8% |
| 2 | 0.10 | 0.25 | 0.50% | 0.56% | 4.5% |
| 5 | 0.08 | 0.21 | 0.42% | 0.39% | 3.1% |
| 10 | 0.04 | 0.15 | 0.23% | 0.32% | 2.5% |
| 20 | 0.00 | 0.11 | 0.02% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.79 | 0.77 | 0.72 | 0.76 | 0.80 | 0.74 | 0.75 | 0.72 | 0.73 | 0.69 | 0.67 | 0.72 | 0.73 | 0.72 | 0.73 | 0.66 | 0.66 | 0.63 | 0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.53 | 0.56 | 0.42 |
| 2013 | 1.03 | 1.26 | 0.99 |
| 2014 | 0.30 | 0.30 | 0.11 |
| 2015 | 1.74 | 0.93 | 0.81 |
| 2016 | -0.36 | -1.03 | -1.17 |
| 2017 | 0.31 | -0.37 | -0.54 |
| 2018 | 1.00 | 0.20 | -0.01 |
| 2019 | 1.34 | 0.60 | 0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.84 | 0.99 |
