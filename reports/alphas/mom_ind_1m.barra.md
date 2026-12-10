# mom_ind_1m.barra

Industry 1-month return (industries continue at 1 month).

Family C, catalogue idea C3; neutralisation: market+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year | -0.01% / 0.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.05 | 0.02 | 0.03 | 0.25 | 0.16 | 0.14 | 0.01 | -0.09 | 0.11 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | -0.06 | -4.71% | 4.29% | 34.1% |
| 2 | -0.83 | -0.05 | -2.41% | 2.02% | 16.0% |
| 5 | -0.66 | -0.05 | -1.94% | 1.55% | 12.3% |
| 10 | -0.54 | -0.00 | -1.59% | 1.34% | 10.6% |
| 20 | -0.40 | 0.08 | -1.20% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.16 | -0.06 | -0.22 | -0.22 | -0.13 | -0.08 | -0.02 | -0.10 | -0.14 | -0.12 | -0.11 | -0.08 | -0.06 | -0.09 | -0.02 | -0.01 | 0.05 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | -0.84 | -1.33 |
| 2013 | 0.87 | 1.72 | 1.16 |
| 2014 | -0.21 | 1.40 | 1.00 |
| 2015 | -1.07 | -0.94 | -1.43 |
| 2016 | -0.91 | 0.06 | -0.39 |
| 2017 | -0.22 | -0.28 | -0.77 |
| 2018 | 0.32 | -0.24 | -0.74 |
| 2019 | -0.70 | -0.37 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.31 | -0.10 |
