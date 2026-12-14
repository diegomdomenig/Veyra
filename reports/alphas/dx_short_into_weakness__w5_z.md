# dx_short_into_weakness__w5_z

Minus the 5-session sum of abnormal SVR (z vs own 63 sessions) on days the stock fell against its SIC2 industry (shorting into weakness) [w=5, z].

Family D, catalogue idea S3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.76 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 9.4% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year | 0.92% / -0.18% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.24 | -0.09 | 0.13 | -0.02 | -0.07 | 0.28 | 0.01 | 0.25 | 0.13 | -0.10 | -0.09 | -0.07 | -0.04 | 0.03 | 0.18 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.44 | 1.19 | -4.52% | 5.83% | 46.3% |
| 2 | -1.86 | 0.79 | -2.43% | 3.21% | 25.5% |
| 5 | -1.14 | 0.68 | -1.50% | 2.15% | 17.0% |
| 10 | -0.72 | 0.63 | -0.97% | 1.56% | 12.4% |
| 20 | -0.48 | 0.53 | -0.68% | 1.19% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.12 | 0.12 | 0.02 | -0.01 | 0.04 | 0.06 | 0.05 | 0.05 | 0.07 | 0.07 | 0.07 | 0.05 | 0.10 | 0.16 | 0.16 | 0.18 | 0.21 | 0.20 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | 1.07 | -0.09 |
| 2013 | 0.59 | 1.73 | 0.51 |
| 2014 | 0.51 | 1.48 | 0.29 |
| 2015 | 0.23 | 0.57 | -0.45 |
| 2016 | 0.20 | -0.29 | -1.16 |
| 2017 | 0.37 | 0.56 | -0.43 |
| 2018 | -0.14 | 0.17 | -0.87 |
| 2019 | -0.15 | -0.39 | -1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.25 | 0.09 |
