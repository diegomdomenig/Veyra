# rev_close_vwap.barra

Minus log(close / VWAP) today.

Family A, catalogue idea A8; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0111 |
| IC information ratio, annualised | 3.25 |
| IC t-stat (Newey-West, 10 lags) | 7.65 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 5.74 |
| Sharpe, gross, best half-life | 2.46 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -2.94 |
| Sharpe, net of the cost model ($100M) | -2.33 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 36.8% |
| cost-model cost a year | 7.66% |
| long leg / short leg excess return a year | 2.08% / 2.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.00 | 0.00 | 0.03 | 0.02 | 0.03 | -0.03 | 0.00 | 0.03 | 0.01 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.31 | 5.74 | -6.36% | 17.16% | 136.2% |
| 2 | -0.83 | 4.78 | -1.51% | 9.90% | 78.6% |
| 5 | -0.50 | 3.54 | -0.85% | 6.57% | 52.2% |
| 10 | -0.50 | 2.46 | -0.83% | 4.64% | 36.8% |
| 20 | -0.52 | 1.61 | -0.87% | 3.28% | 26.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.11 | 0.16 | 0.07 | 0.08 | -0.22 | 0.01 | 0.12 | -0.05 | 0.14 | -0.07 | -0.02 | 0.28 | 0.05 | 0.07 | -0.00 | 0.02 | -0.08 | 0.05 | 0.06 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.64 | 2.64 | -0.37 |
| 2013 | 0.95 | 3.93 | 0.87 |
| 2014 | 1.34 | 1.56 | -1.42 |
| 2015 | 1.05 | 4.17 | 1.39 |
| 2016 | 1.20 | 1.14 | -1.67 |
| 2017 | 0.52 | 1.58 | -1.65 |
| 2018 | 1.35 | 0.64 | -2.34 |
| 2019 | 1.86 | 3.95 | 0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.83 | 1.96 |
