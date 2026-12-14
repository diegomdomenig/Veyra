# dx_reserve_release__q2_z

Reserve builds: change over q quarters of allowance for doubtful accounts / gross receivables plus warranty accrual / TTM revenue (whichever the firm reports); positive for builds, negative for releases [q=2, z].

Family D, catalogue idea FN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.45% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 42% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.01 | -0.04 | -0.01 | 0.05 | -0.03 | -0.00 | -0.03 | -0.06 | -0.03 | -0.01 | -0.07 | -0.04 | 0.04 | 0.02 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.26 | -1.62% | 0.64% | 5.1% |
| 2 | -0.51 | -0.24 | -1.38% | 0.48% | 3.8% |
| 5 | -0.52 | -0.27 | -1.42% | 0.44% | 3.5% |
| 10 | -0.53 | -0.28 | -1.43% | 0.41% | 3.3% |
| 20 | -0.52 | -0.29 | -1.42% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.12 | -0.10 | -0.09 | -0.09 | -0.07 | -0.07 | -0.05 | -0.04 | -0.05 | -0.08 | -0.07 | -0.07 | -0.07 | -0.05 | -0.05 | -0.06 | -0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.41 | -0.62 | -0.89 |
| 2013 | 0.05 | -0.30 | -0.61 |
| 2014 | 0.43 | 0.41 | 0.15 |
| 2015 | -0.17 | -2.52 | -2.82 |
| 2016 | -0.77 | -0.28 | -0.57 |
| 2017 | 0.20 | 0.54 | 0.27 |
| 2018 | -0.30 | 0.06 | -0.19 |
| 2019 | 0.12 | 0.49 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.16 | -0.24 |
