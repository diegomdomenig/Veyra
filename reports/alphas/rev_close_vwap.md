# rev_close_vwap

Minus log(close / VWAP) today.

Family A, catalogue idea A8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0107 |
| IC information ratio, annualised | 2.77 |
| IC t-stat (Newey-West, 10 lags) | 6.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 4.71 |
| Sharpe, gross, best half-life | 2.11 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -1.58 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 35.4% |
| cost-model cost a year | 7.30% |
| long leg / short leg excess return a year | 2.48% / 2.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.22 | 0.08 | -0.07 | -0.07 | 0.08 | -0.30 | -0.48 | -0.16 | -0.11 | 0.11 | 0.19 | 0.10 | 0.20 | -0.07 | 0.36 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.06 | 4.71 | -6.75% | 16.90% | 134.1% |
| 2 | -0.50 | 3.99 | -1.11% | 9.64% | 76.5% |
| 5 | -0.00 | 3.04 | -0.00% | 6.33% | 50.3% |
| 10 | 0.01 | 2.11 | 0.02% | 4.46% | 35.4% |
| 20 | -0.13 | 1.27 | -0.32% | 3.13% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.07 | 0.14 | 0.12 | 0.11 | -0.18 | 0.05 | 0.15 | -0.06 | 0.11 | -0.06 | -0.04 | 0.27 | 0.02 | 0.04 | -0.05 | -0.00 | -0.08 | 0.04 | 0.02 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | 3.44 | 1.04 |
| 2013 | 1.06 | 3.94 | 1.41 |
| 2014 | 1.31 | 0.23 | -1.68 |
| 2015 | 1.09 | 2.36 | 0.54 |
| 2016 | 1.06 | 1.84 | -0.12 |
| 2017 | 0.69 | 1.71 | -0.65 |
| 2018 | 1.33 | 0.73 | -1.29 |
| 2019 | 1.49 | 3.36 | 1.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.76 | 1.98 |
