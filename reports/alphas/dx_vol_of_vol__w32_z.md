# dx_vol_of_vol__w32_z

Minus the standard deviation of log daily realised variance (5-minute, to 15:30) over W sessions [W=32, z].

Family D, catalogue idea V3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.18 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | 0.32% / 0.13% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.23 | 0.20 | -0.07 | -0.03 | -0.02 | -0.09 | -0.02 | -0.10 | -0.27 | 0.05 | 0.05 | -0.04 | -0.09 | 0.01 | 0.19 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.45 | -1.75% | 2.30% | 18.2% |
| 2 | -0.47 | 0.42 | -0.83% | 1.32% | 10.5% |
| 5 | -0.32 | 0.39 | -0.56% | 1.00% | 7.9% |
| 10 | -0.31 | 0.30 | -0.53% | 0.80% | 6.3% |
| 20 | -0.34 | 0.16 | -0.59% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.26 | 0.26 | 0.21 | 0.20 | 0.16 | 0.17 | 0.17 | 0.14 | 0.10 | 0.10 | 0.09 | 0.10 | 0.06 | 0.04 | 0.01 | 0.01 | 0.01 | 0.01 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 0.39 | -0.16 |
| 2013 | 0.07 | -0.41 | -1.07 |
| 2014 | 0.13 | 0.40 | -0.24 |
| 2015 | 0.47 | -0.12 | -0.60 |
| 2016 | 0.83 | 1.50 | 0.96 |
| 2017 | 0.62 | -0.78 | -1.60 |
| 2018 | 0.15 | -0.79 | -1.42 |
| 2019 | 0.05 | 1.97 | 1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.42 | 0.25 |
