# dx_comp_window_selling__d2_z

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=2, z].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, best half-life | -0.45 |
| **Sharpe, net of 5 bps/side** | **-0.99** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.18% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.12 | 0.13 | -0.09 | -0.18 | 0.13 | -0.01 | 0.00 | 0.13 | 0.07 | -0.01 | 0.14 | 0.12 | -0.11 | 0.13 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.69 | -0.67 | -7.06% | 5.72% | 45.4% |
| 2 | -1.54 | -0.29 | -3.30% | 2.44% | 19.4% |
| 5 | -1.18 | -0.23 | -2.03% | 1.38% | 10.9% |
| 10 | -1.04 | -0.32 | -1.59% | 0.85% | 6.8% |
| 20 | -0.99 | -0.45 | -1.45% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.32 | 0.09 | -0.07 | 0.16 | 0.20 | 0.14 | -0.01 | 0.22 | 0.32 | 0.51 | 0.37 | 0.02 | -0.19 | 0.04 | -0.10 | 0.12 | -0.25 | -0.46 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.48 | -0.78 | -1.33 |
| 2013 | 0.82 | -2.22 | -2.89 |
| 2014 | 0.62 | -3.26 | -3.93 |
| 2015 | -0.78 | -0.42 | -1.08 |
| 2016 | -0.71 | 1.18 | 0.76 |
| 2017 | -1.34 | 0.52 | 0.00 |
| 2018 | 0.82 | -0.47 | -1.03 |
| 2019 | 0.29 | 0.15 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.59 | -0.02 | -0.04 |
