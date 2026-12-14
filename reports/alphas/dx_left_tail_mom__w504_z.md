# dx_left_tail_mom__w504_z

Expected shortfall (mean of the worst 5% daily log returns) over the last W sessions (left-tail momentum) [W=504, z].

Family D, catalogue idea V1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.05% / 1.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | -0.53 | 0.34 | -0.05 | -0.36 | -0.09 | 0.07 | -0.01 | 0.35 | 0.20 | 0.10 | 0.38 | 0.22 | -0.19 | 0.55 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.44 | 0.27% | 0.73% | 5.8% |
| 2 | 0.20 | 0.46 | 0.57% | 0.47% | 3.7% |
| 5 | 0.22 | 0.45 | 0.60% | 0.40% | 3.2% |
| 10 | 0.21 | 0.44 | 0.58% | 0.37% | 2.9% |
| 20 | 0.20 | 0.42 | 0.54% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.21 | 0.21 | 0.22 | 0.23 | 0.24 | 0.24 | 0.26 | 0.26 | 0.27 | 0.27 | 0.28 | 0.27 | 0.26 | 0.24 | 0.25 | 0.25 | 0.26 | 0.27 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | -0.85 | -1.15 |
| 2013 | 0.16 | -0.30 | -0.58 |
| 2014 | 0.36 | 1.18 | 0.91 |
| 2015 | 0.03 | 0.42 | 0.20 |
| 2016 | 0.62 | 1.44 | 1.26 |
| 2017 | 0.12 | 0.33 | 0.09 |
| 2018 | -0.37 | -0.51 | -0.77 |
| 2019 | 0.57 | 1.26 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.28 | -0.13 |
