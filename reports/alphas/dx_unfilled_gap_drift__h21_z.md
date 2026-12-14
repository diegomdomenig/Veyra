# dx_unfilled_gap_drift__h21_z

Linearly decayed H-session mean of z(overnight gap) x unfilled share x abnormal dollar volume [H=21, z].

Family D, catalogue idea P5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | -0.41 |
| **Sharpe, net of 5 bps/side** | **-0.84** |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -1.97% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | -0.44% / -0.51% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.11 | 0.03 | 0.05 | -0.02 | 0.62 | 0.15 | 0.18 | 0.13 | -0.22 | -0.23 | -0.23 | -0.19 | 0.13 | 0.49 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | 0.05 | -2.98% | 2.86% | 22.7% |
| 2 | -1.14 | -0.24 | -2.56% | 1.77% | 14.0% |
| 5 | -1.21 | -0.49 | -2.66% | 1.34% | 10.6% |
| 10 | -1.08 | -0.51 | -2.41% | 1.02% | 8.1% |
| 20 | -0.84 | -0.41 | -1.97% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.07 | 0.05 | 0.00 | 0.02 | 0.01 | 0.09 | 0.04 | 0.07 | 0.09 | 0.12 | 0.14 | 0.13 | 0.09 | 0.06 | -0.02 | -0.01 | 0.02 | 0.02 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.48 | -1.84 | -2.28 |
| 2013 | 0.09 | -0.06 | -0.48 |
| 2014 | 0.02 | 0.56 | 0.10 |
| 2015 | 0.61 | 1.07 | 0.69 |
| 2016 | -0.15 | -3.13 | -3.55 |
| 2017 | 0.04 | 1.23 | 0.80 |
| 2018 | -0.09 | -0.07 | -0.48 |
| 2019 | -0.37 | -1.03 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.11 | -0.14 |
