# dx_comp_window_selling__d4_z

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=4, z].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.65 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.95 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-1.15** |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year | 0.09% / -0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.10 | 0.13 | -0.10 | -0.19 | 0.19 | 0.02 | 0.04 | 0.13 | 0.03 | -0.03 | 0.08 | 0.06 | -0.07 | 0.13 | -1.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.65 | -0.95 | -11.12% | 7.98% | 63.3% |
| 2 | -2.59 | -0.73 | -6.15% | 4.18% | 33.2% |
| 5 | -1.87 | -0.45 | -3.56% | 2.45% | 19.5% |
| 10 | -1.39 | -0.33 | -2.32% | 1.53% | 12.1% |
| 20 | -1.15 | -0.38 | -1.78% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.15 | -0.17 | -0.28 | -0.30 | -0.06 | 0.02 | -0.09 | 0.01 | -0.11 | -0.03 | -0.07 | -0.17 | -0.26 | -0.05 | -0.16 | 0.09 | -0.22 | -0.26 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.87 | -0.46 | -1.18 |
| 2013 | -0.04 | -1.86 | -2.82 |
| 2014 | -0.47 | -2.74 | -3.68 |
| 2015 | -1.03 | 0.58 | -0.24 |
| 2016 | 0.46 | 0.30 | -0.32 |
| 2017 | -0.88 | -0.24 | -1.04 |
| 2018 | 0.91 | -0.47 | -1.24 |
| 2019 | 0.65 | 0.82 | 0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.01 | 0.03 |
