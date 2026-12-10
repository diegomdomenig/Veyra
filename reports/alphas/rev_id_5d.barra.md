# rev_id_5d.barra

Minus the 5-session intraday (open-to-close) return.

Family A, catalogue idea A1; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.76 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-1.37** |
| Sharpe, net, traded one session later | -1.54 |
| Sharpe, net of the cost model ($100M) | -1.82 |
| annual return, net of 5 bps | -2.26% |
| daily turnover | 13.1% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year | -0.26% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.07 | 0.03 | 0.04 | 0.18 | 0.03 | 0.11 | -0.04 | -0.13 | 0.04 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.31 | 0.98 | -7.21% | 8.60% | 68.2% |
| 2 | -2.05 | 0.81 | -3.37% | 4.44% | 35.3% |
| 5 | -1.51 | 0.48 | -2.50% | 3.04% | 24.2% |
| 10 | -1.38 | 0.12 | -2.29% | 2.23% | 17.7% |
| 20 | -1.37 | -0.22 | -2.26% | 1.65% | 13.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.20 | 0.23 | 0.19 | 0.15 | 0.05 | 0.06 | 0.11 | 0.05 | 0.07 | 0.23 | 0.14 | 0.07 | 0.11 | 0.15 | -0.01 | -0.01 | -0.11 | -0.23 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | -1.00 | -2.16 |
| 2013 | 0.49 | 2.07 | 0.86 |
| 2014 | 0.15 | -0.37 | -1.50 |
| 2015 | 0.59 | 0.72 | -0.36 |
| 2016 | 0.08 | -1.84 | -2.87 |
| 2017 | 0.44 | -0.01 | -1.47 |
| 2018 | -0.25 | -2.04 | -3.14 |
| 2019 | 0.46 | 1.02 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.16 | 0.59 |
