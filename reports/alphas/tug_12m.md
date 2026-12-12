# tug_12m

12-1 month overnight minus intraday return (overnight/intraday tug of war).

Family C, catalogue idea C16,G12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -1.14 |
| IC t-stat (Newey-West, 10 lags) | -3.07 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.00 |
| Sharpe, gross, best half-life | -0.81 |
| **Sharpe, net of 5 bps/side** | **-1.11** |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -2.01% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | -0.42% / -1.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.07 | 0.09 | -0.11 | -0.02 | 0.13 | -0.45 | -0.06 | -0.12 | -0.17 | 0.19 | 0.16 | 0.03 | 0.13 | 0.01 | 0.30 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | -1.00 | -3.03% | 0.96% | 7.6% |
| 2 | -1.37 | -0.96 | -2.49% | 0.49% | 3.9% |
| 5 | -1.26 | -0.92 | -2.30% | 0.38% | 3.0% |
| 10 | -1.20 | -0.88 | -2.18% | 0.32% | 2.6% |
| 20 | -1.11 | -0.81 | -2.01% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.36 | -0.33 | -0.35 | -0.35 | -0.37 | -0.36 | -0.37 | -0.37 | -0.36 | -0.35 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.38 | -0.39 | -0.38 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.70 | -1.01 | -1.29 |
| 2013 | -0.43 | -1.97 | -2.30 |
| 2014 | 0.14 | 0.48 | 0.14 |
| 2015 | -0.31 | -1.57 | -1.92 |
| 2016 | -0.06 | -1.13 | -1.43 |
| 2017 | -0.03 | -1.27 | -1.64 |
| 2018 | -0.84 | 0.07 | -0.20 |
| 2019 | -0.78 | -0.47 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.48 | -0.19 |
