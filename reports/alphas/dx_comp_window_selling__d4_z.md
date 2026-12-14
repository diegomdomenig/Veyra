# dx_comp_window_selling__d4_z

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=4, z].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.97 |
| Sharpe, gross, best half-life | -0.41 |
| **Sharpe, net of 5 bps/side** | **-1.01** |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | -0.20% / -0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 61% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.12 | 0.12 | -0.09 | -0.18 | 0.17 | -0.00 | 0.04 | 0.13 | 0.05 | -0.02 | 0.11 | 0.10 | -0.10 | 0.14 | -1.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.71 | -0.97 | -7.72% | 5.58% | 44.3% |
| 2 | -1.58 | -0.25 | -3.59% | 2.76% | 21.9% |
| 5 | -1.17 | -0.12 | -2.11% | 1.64% | 13.0% |
| 10 | -1.05 | -0.24 | -1.67% | 1.04% | 8.3% |
| 20 | -1.01 | -0.41 | -1.51% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.00 | 0.13 | 0.14 | 0.34 | 0.12 | -0.05 | 0.20 | 0.06 | 0.15 | 0.29 | 0.12 | -0.05 | -0.21 | -0.03 | -0.21 | -0.18 | -0.39 | -0.29 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | -0.83 | -1.41 |
| 2013 | 0.39 | -1.83 | -2.58 |
| 2014 | 0.19 | -2.89 | -3.65 |
| 2015 | -0.45 | -0.14 | -0.84 |
| 2016 | -0.08 | 0.71 | 0.25 |
| 2017 | -1.11 | 0.09 | -0.49 |
| 2018 | 1.34 | -0.46 | -1.05 |
| 2019 | 0.03 | 0.80 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | 0.18 | 0.19 |
