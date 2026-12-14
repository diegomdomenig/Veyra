# dx_comp_window_selling

Employee selling when the trading window reopens: minus TTM stock-based compensation / market cap (cross-sectional rank), held from the session after the earnings reaction day for d sessions; 0 for names outside the window [d=4, rank].

Family D, catalogue idea F8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.46 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.90 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-1.20** |
| Sharpe, net, traded one session later | -1.08 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.66% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year | 0.17% / -0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.10 | 0.12 | -0.10 | -0.18 | 0.18 | 0.02 | 0.03 | 0.12 | 0.02 | -0.03 | 0.07 | 0.06 | -0.06 | 0.11 | -1.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.75 | -0.90 | -11.03% | 8.13% | 64.6% |
| 2 | -2.58 | -0.60 | -5.84% | 4.24% | 33.7% |
| 5 | -1.85 | -0.34 | -3.33% | 2.46% | 19.5% |
| 10 | -1.40 | -0.24 | -2.14% | 1.52% | 12.0% |
| 20 | -1.20 | -0.34 | -1.66% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.11 | -0.13 | -0.27 | -0.23 | -0.04 | -0.05 | -0.09 | -0.00 | -0.08 | -0.03 | -0.07 | -0.22 | -0.28 | -0.11 | -0.18 | 0.10 | -0.23 | -0.22 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.71 | -0.13 | -0.95 |
| 2013 | -0.08 | -2.50 | -3.59 |
| 2014 | -0.39 | -3.12 | -4.14 |
| 2015 | -1.00 | 0.98 | 0.10 |
| 2016 | 0.48 | 0.20 | -0.50 |
| 2017 | -0.72 | -0.13 | -1.01 |
| 2018 | 0.97 | -0.10 | -0.95 |
| 2019 | 0.73 | 0.87 | 0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.10 | 0.09 |
