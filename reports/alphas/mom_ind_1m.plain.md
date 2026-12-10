# mom_ind_1m.plain

Industry 1-month return (industries continue at 1 month).

Family C, catalogue idea C3; neutralisation: market; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | -0.47% / 0.78% |
| beta to the equal-weighted market | -0.10 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.37 | -0.15 | 0.08 | 0.01 | 0.40 | 0.26 | 0.21 | 0.07 | -0.14 | 0.31 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.17 | -4.81% | 3.77% | 29.9% |
| 2 | -0.62 | -0.19 | -2.87% | 1.75% | 13.9% |
| 5 | -0.45 | -0.13 | -2.16% | 1.28% | 10.1% |
| 10 | -0.29 | -0.04 | -1.46% | 1.03% | 8.2% |
| 20 | -0.14 | 0.06 | -0.76% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.30 | -0.20 | -0.33 | -0.27 | -0.13 | -0.10 | -0.01 | -0.07 | -0.04 | -0.09 | -0.05 | -0.01 | 0.00 | -0.01 | 0.04 | -0.01 | 0.15 | 0.29 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.87 | -0.67 | -0.89 |
| 2013 | 0.83 | 1.02 | 0.73 |
| 2014 | -0.34 | 1.28 | 1.12 |
| 2015 | -0.73 | 0.06 | -0.11 |
| 2016 | -1.74 | -0.55 | -0.73 |
| 2017 | -0.25 | 0.03 | -0.19 |
| 2018 | 0.06 | -0.14 | -0.38 |
| 2019 | -1.43 | -0.61 | -0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.49 | -0.32 |
