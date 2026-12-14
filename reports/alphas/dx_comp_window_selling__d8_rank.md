# dx_comp_window_selling__d8_rank

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=8, rank].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.98** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 6.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year | 0.11% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.10 | 0.12 | -0.10 | -0.19 | 0.19 | 0.03 | 0.04 | 0.13 | 0.02 | -0.03 | 0.07 | 0.06 | -0.06 | 0.12 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.87 | -0.53 | -6.42% | 5.00% | 39.7% |
| 2 | -1.72 | -0.14 | -3.47% | 2.94% | 23.3% |
| 5 | -1.28 | -0.05 | -2.25% | 1.92% | 15.2% |
| 10 | -1.02 | -0.06 | -1.58% | 1.24% | 9.8% |
| 20 | -0.98 | -0.24 | -1.37% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.16 | -0.07 | -0.15 | -0.05 | 0.03 | -0.06 | -0.02 | -0.09 | -0.15 | -0.12 | -0.18 | -0.08 | -0.16 | -0.12 | -0.24 | -0.12 | -0.23 | -0.26 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.58 | -0.06 | -0.75 |
| 2013 | -0.15 | -2.36 | -3.30 |
| 2014 | -0.45 | -2.80 | -3.68 |
| 2015 | -0.97 | 0.80 | 0.04 |
| 2016 | -0.01 | 0.51 | -0.09 |
| 2017 | -0.40 | -0.00 | -0.77 |
| 2018 | 0.59 | -0.03 | -0.74 |
| 2019 | 0.62 | 0.77 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | 0.13 | 0.03 |
