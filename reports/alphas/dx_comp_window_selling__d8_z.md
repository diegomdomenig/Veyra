# dx_comp_window_selling__d8_z

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=8, z].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.89** |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 6.0% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year | -0.02% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.11 | 0.13 | -0.10 | -0.20 | 0.20 | 0.03 | 0.05 | 0.14 | 0.04 | -0.02 | 0.08 | 0.07 | -0.07 | 0.15 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.94 | -0.50 | -6.61% | 5.26% | 41.8% |
| 2 | -1.69 | -0.20 | -3.50% | 2.84% | 22.5% |
| 5 | -1.29 | -0.15 | -2.35% | 1.83% | 14.5% |
| 10 | -0.99 | -0.13 | -1.66% | 1.19% | 9.5% |
| 20 | -0.89 | -0.25 | -1.39% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.07 | -0.05 | -0.07 | -0.08 | 0.08 | 0.02 | -0.01 | -0.01 | -0.12 | -0.02 | -0.09 | -0.05 | -0.32 | -0.28 | -0.28 | -0.18 | -0.23 | -0.21 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | -0.31 | -0.91 |
| 2013 | -0.26 | -1.61 | -2.44 |
| 2014 | -0.50 | -2.22 | -3.00 |
| 2015 | -1.03 | 0.32 | -0.38 |
| 2016 | 0.56 | 0.55 | 0.04 |
| 2017 | -0.70 | -0.21 | -0.86 |
| 2018 | 0.54 | -0.42 | -1.03 |
| 2019 | 0.63 | 0.97 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.13 | -0.00 |
