# dx_comp_window_selling__d2_rank

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=2, rank].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.79 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-1.33** |
| Sharpe, net, traded one session later | -1.24 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 8.5% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year | 0.19% / -0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.09 | 0.12 | -0.09 | -0.17 | 0.18 | 0.02 | 0.03 | 0.12 | 0.02 | -0.04 | 0.06 | 0.05 | -0.06 | 0.11 | -1.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.30 | -0.79 | -16.67% | 13.37% | 106.1% |
| 2 | -3.24 | -0.81 | -7.82% | 5.62% | 44.6% |
| 5 | -2.31 | -0.56 | -4.24% | 2.97% | 23.6% |
| 10 | -1.67 | -0.36 | -2.58% | 1.77% | 14.0% |
| 20 | -1.33 | -0.38 | -1.85% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | 0.03 | -0.01 | -0.19 | -0.24 | -0.22 | -0.20 | -0.06 | -0.22 | -0.13 | 0.02 | -0.15 | -0.24 | -0.05 | -0.09 | -0.27 | 0.11 | -0.23 | -0.19 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.78 | -0.27 | -1.17 |
| 2013 | 0.44 | -2.53 | -3.72 |
| 2014 | -0.73 | -3.42 | -4.54 |
| 2015 | -0.51 | 0.88 | -0.06 |
| 2016 | 0.18 | 0.19 | -0.61 |
| 2017 | -0.24 | -0.04 | -1.02 |
| 2018 | 0.19 | -0.01 | -0.97 |
| 2019 | 0.79 | 0.83 | -0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.64 | -0.20 | 0.01 |
