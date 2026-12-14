# dx_comp_window_selling__d8_z

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=8, z].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.89 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, best half-life | -0.26 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year | 0.03% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.10 | 0.13 | -0.10 | -0.21 | 0.20 | 0.02 | 0.05 | 0.14 | 0.03 | -0.03 | 0.08 | 0.06 | -0.07 | 0.14 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | -0.65 | -6.62% | 4.84% | 38.4% |
| 2 | -1.78 | -0.32 | -3.81% | 2.87% | 22.8% |
| 5 | -1.33 | -0.18 | -2.50% | 1.92% | 15.2% |
| 10 | -1.03 | -0.14 | -1.76% | 1.27% | 10.1% |
| 20 | -0.91 | -0.26 | -1.46% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.19 | -0.08 | -0.11 | -0.07 | 0.02 | -0.03 | -0.02 | -0.08 | -0.16 | -0.12 | -0.17 | -0.10 | -0.14 | -0.11 | -0.25 | -0.23 | -0.23 | -0.26 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | -0.29 | -0.89 |
| 2013 | -0.07 | -1.71 | -2.53 |
| 2014 | -0.40 | -2.34 | -3.15 |
| 2015 | -0.95 | 0.46 | -0.24 |
| 2016 | -0.02 | 0.65 | 0.13 |
| 2017 | -0.55 | -0.24 | -0.93 |
| 2018 | 0.45 | -0.50 | -1.14 |
| 2019 | 0.43 | 0.87 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | 0.11 | -0.04 |
