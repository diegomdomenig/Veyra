# dx_jump_overnight_beta__w252_z

Jump beta: 5-minute beta on SPY over SPY jump buckets (to 15:30) in the last W sessions [W=252, z].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.30% / -0.05% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | 0.21 | -0.12 | -0.01 | 0.25 | 0.22 | -0.05 | 0.20 | -0.17 | -0.17 | -0.08 | -0.16 | -0.19 | 0.14 | 0.22 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.26 | -1.63% | 0.77% | 6.1% |
| 2 | -0.59 | -0.28 | -1.38% | 0.48% | 3.8% |
| 5 | -0.54 | -0.25 | -1.23% | 0.40% | 3.2% |
| 10 | -0.48 | -0.21 | -1.09% | 0.35% | 2.8% |
| 20 | -0.39 | -0.14 | -0.89% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.02 | -0.03 | -0.05 | -0.04 | -0.04 | -0.06 | -0.04 | -0.05 | -0.04 | -0.04 | -0.03 | -0.03 | -0.02 | -0.01 | 0.00 | -0.01 | -0.02 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | 1.19 | 0.83 |
| 2013 | -0.23 | -0.41 | -0.75 |
| 2014 | 0.28 | 0.18 | -0.08 |
| 2015 | 0.24 | 0.33 | 0.04 |
| 2016 | -0.54 | -1.77 | -2.00 |
| 2017 | 0.02 | -0.40 | -0.60 |
| 2018 | 0.52 | 1.03 | 0.84 |
| 2019 | -0.18 | -1.14 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.05 | 0.31 |
