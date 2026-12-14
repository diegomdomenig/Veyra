# dx_comp_window_selling__d2_z

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=2, z].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0034 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.30 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.85 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-1.30** |
| Sharpe, net, traded one session later | -1.20 |
| Sharpe, net of the cost model ($100M) | -1.66 |
| annual return, net of 5 bps | -1.95% |
| daily turnover | 8.4% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year | 0.12% / -0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.10 | 0.13 | -0.10 | -0.19 | 0.19 | 0.02 | 0.04 | 0.12 | 0.02 | -0.04 | 0.07 | 0.05 | -0.07 | 0.12 | -1.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.26 | -0.85 | -16.87% | 13.26% | 105.2% |
| 2 | -3.21 | -0.88 | -7.93% | 5.51% | 43.7% |
| 5 | -2.30 | -0.63 | -4.36% | 2.92% | 23.2% |
| 10 | -1.65 | -0.43 | -2.69% | 1.74% | 13.8% |
| 20 | -1.30 | -0.43 | -1.95% | 1.05% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | 0.05 | 0.03 | -0.19 | -0.27 | -0.21 | -0.14 | -0.06 | -0.20 | -0.16 | -0.02 | -0.15 | -0.17 | -0.05 | -0.15 | -0.28 | 0.10 | -0.21 | -0.19 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.70 | -0.51 | -1.33 |
| 2013 | 0.49 | -2.01 | -3.09 |
| 2014 | -0.35 | -3.06 | -4.10 |
| 2015 | -0.50 | 0.61 | -0.29 |
| 2016 | 0.07 | 0.25 | -0.47 |
| 2017 | -0.32 | -0.12 | -1.01 |
| 2018 | 0.20 | -0.45 | -1.32 |
| 2019 | 0.58 | 0.73 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | -0.20 | 0.04 |
