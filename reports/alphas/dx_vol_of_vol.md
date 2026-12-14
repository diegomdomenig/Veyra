# dx_vol_of_vol

Minus the standard deviation of log daily realised variance (5-minute, to 15:30) over W sessions [W=63, rank].

Family D, catalogue idea V3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.33% / -0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | 0.19 | -0.03 | 0.01 | -0.03 | -0.03 | -0.01 | -0.12 | -0.14 | 0.08 | 0.02 | -0.10 | -0.12 | 0.01 | 0.12 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.06 | -1.82% | 1.48% | 11.7% |
| 2 | -0.88 | -0.18 | -1.36% | 0.83% | 6.6% |
| 5 | -0.77 | -0.20 | -1.19% | 0.63% | 5.0% |
| 10 | -0.73 | -0.24 | -1.14% | 0.51% | 4.1% |
| 20 | -0.72 | -0.29 | -1.14% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.06 | -0.05 | -0.06 | -0.07 | -0.06 | -0.05 | -0.07 | -0.08 | -0.08 | -0.08 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | 0.23 | -0.20 |
| 2013 | -0.47 | -1.34 | -1.80 |
| 2014 | 0.14 | 0.08 | -0.27 |
| 2015 | 0.29 | -0.28 | -0.64 |
| 2016 | 0.18 | 0.12 | -0.27 |
| 2017 | 0.01 | -1.94 | -2.46 |
| 2018 | 0.19 | -0.18 | -0.71 |
| 2019 | -0.11 | 0.52 | 0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.09 | -0.06 |
