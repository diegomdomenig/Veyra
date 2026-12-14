# dx_jump_drift__w21_z

Sum of signed jump returns (5-minute to 15:30 and overnight) over W sessions, over 63-session volatility [W=21, z].

Family D, catalogue idea M7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-1.05** |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -1.65% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year | -0.42% / -0.25% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | 0.08 | 0.05 | 0.02 | -0.01 | 0.41 | 0.08 | 0.13 | 0.09 | -0.19 | -0.15 | -0.20 | -0.12 | 0.11 | 0.24 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | -0.30 | -3.33% | 2.60% | 20.7% |
| 2 | -1.62 | -0.45 | -2.49% | 1.56% | 12.3% |
| 5 | -1.47 | -0.52 | -2.25% | 1.21% | 9.6% |
| 10 | -1.28 | -0.49 | -1.96% | 0.96% | 7.6% |
| 20 | -1.05 | -0.43 | -1.65% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.04 | 0.02 | 0.02 | 0.05 | 0.04 | 0.07 | 0.01 | 0.00 | 0.05 | 0.04 | 0.06 | 0.05 | 0.05 | 0.01 | 0.05 | 0.07 | 0.01 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | -0.37 | -0.98 |
| 2013 | 0.01 | -0.13 | -0.81 |
| 2014 | -0.09 | 0.19 | -0.48 |
| 2015 | 0.37 | -0.05 | -0.64 |
| 2016 | -0.32 | -3.13 | -3.69 |
| 2017 | 0.10 | 0.86 | 0.19 |
| 2018 | 0.07 | 0.50 | -0.07 |
| 2019 | -0.06 | -0.95 | -1.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.15 | -0.05 |
