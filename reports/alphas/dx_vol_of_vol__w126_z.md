# dx_vol_of_vol__w126_z

Minus the standard deviation of log daily realised variance (5-minute, to 15:30) over W sessions [W=126, z].

Family D, catalogue idea V3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.14% / 0.45% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.04 | 0.03 | 0.03 | 0.03 | -0.07 | 0.11 | 0.05 | -0.02 | -0.13 | 0.06 | -0.06 | -0.12 | -0.15 | 0.03 | 0.13 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.25 | -0.71% | 0.95% | 7.6% |
| 2 | -0.18 | 0.25 | -0.35% | 0.58% | 4.6% |
| 5 | -0.12 | 0.25 | -0.24% | 0.46% | 3.7% |
| 10 | -0.12 | 0.22 | -0.23% | 0.40% | 3.2% |
| 20 | -0.15 | 0.18 | -0.27% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.15 | 0.13 | 0.12 | 0.11 | 0.11 | 0.09 | 0.09 | 0.08 | 0.08 | 0.06 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.03 | 0.05 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | 1.29 | 0.89 |
| 2013 | -0.20 | -1.43 | -1.86 |
| 2014 | 0.22 | 0.22 | -0.06 |
| 2015 | 0.96 | 1.23 | 0.99 |
| 2016 | -0.11 | -0.17 | -0.53 |
| 2017 | -0.14 | -1.24 | -1.73 |
| 2018 | 0.37 | -0.02 | -0.45 |
| 2019 | 0.07 | 0.74 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.05 | 0.04 |
