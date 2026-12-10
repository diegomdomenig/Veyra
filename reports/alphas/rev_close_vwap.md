# rev_close_vwap

Minus log(close / VWAP) today.

Family A, catalogue idea A8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0107 |
| IC information ratio, annualised | 2.76 |
| IC t-stat (Newey-West, 10 lags) | 6.66 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 4.74 |
| Sharpe, gross, best half-life | 3.04 |
| **Sharpe, net of 5 bps/side** | **0.00** |
| Sharpe, net, traded one session later | -2.34 |
| Sharpe, net of the cost model ($100M) | -2.09 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 50.3% |
| cost-model cost a year | 10.84% |
| long leg / short leg excess return a year | 3.38% / 3.22% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.23 | 0.10 | -0.02 | -0.02 | -0.18 | -0.57 | -0.14 | -0.08 | 0.08 | 0.36 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.03 | 4.74 | -6.69% | 16.90% | 134.2% |
| 2 | -0.48 | 4.01 | -1.06% | 9.64% | 76.5% |
| 5 | 0.00 | 3.04 | 0.00% | 6.33% | 50.3% |
| 10 | -0.00 | 2.09 | -0.01% | 4.47% | 35.4% |
| 20 | -0.15 | 1.24 | -0.37% | 3.14% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.07 | 0.14 | 0.12 | 0.10 | -0.18 | 0.05 | 0.15 | -0.06 | 0.11 | -0.07 | -0.05 | 0.26 | 0.02 | 0.04 | -0.05 | -0.00 | -0.08 | 0.04 | 0.03 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | 4.10 | 0.55 |
| 2013 | 1.05 | 5.12 | 1.43 |
| 2014 | 1.32 | 1.21 | -1.51 |
| 2015 | 1.11 | 3.42 | 0.78 |
| 2016 | 1.06 | 2.83 | 0.07 |
| 2017 | 0.70 | 2.90 | -0.53 |
| 2018 | 1.31 | 1.72 | -1.30 |
| 2019 | 1.49 | 3.80 | 0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.76 | 1.98 |
