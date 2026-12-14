# dx_unfilled_gap_drift__h10_z

Linearly decayed H-session mean of z(overnight gap) x unfilled share x abnormal dollar volume [H=10, z].

Family D, catalogue idea P5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -1.91 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | -0.37 |
| **Sharpe, net of 5 bps/side** | **-0.90** |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -2.10% |
| daily turnover | 7.8% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year | -0.33% / -0.50% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.22 | 0.09 | 0.04 | 0.07 | -0.03 | 0.60 | 0.23 | 0.19 | 0.12 | -0.22 | -0.23 | -0.22 | -0.21 | 0.12 | 0.48 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.14 | -4.81% | 4.93% | 39.1% |
| 2 | -1.35 | 0.02 | -3.08% | 2.88% | 22.8% |
| 5 | -1.30 | -0.27 | -2.86% | 2.01% | 15.9% |
| 10 | -1.17 | -0.41 | -2.57% | 1.42% | 11.3% |
| 20 | -0.90 | -0.37 | -2.10% | 0.99% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | 0.00 | -0.03 | -0.06 | -0.02 | 0.03 | 0.15 | 0.09 | 0.17 | 0.23 | 0.21 | 0.20 | 0.17 | 0.11 | 0.07 | -0.06 | -0.07 | -0.04 | -0.06 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.46 | -2.07 | -2.64 |
| 2013 | -0.19 | -0.07 | -0.60 |
| 2014 | -0.29 | 0.53 | -0.02 |
| 2015 | -0.08 | 1.56 | 1.11 |
| 2016 | -0.28 | -2.82 | -3.38 |
| 2017 | -0.13 | 0.70 | 0.12 |
| 2018 | -0.42 | -0.34 | -0.87 |
| 2019 | -0.10 | -0.80 | -1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.30 | -0.39 |
