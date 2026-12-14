# dx_jump_overnight_beta__w504_rank

Jump beta: 5-minute beta on SPY over SPY jump buckets (to 15:30) in the last W sessions [W=504, rank].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, best half-life | -0.55 |
| **Sharpe, net of 5 bps/side** | **-0.85** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | -0.61% / -0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.21 | 0.13 | -0.11 | 0.03 | 0.24 | 0.03 | -0.05 | 0.09 | -0.17 | -0.13 | -0.01 | -0.11 | -0.12 | 0.12 | 0.15 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.52 | -1.68% | 0.55% | 4.4% |
| 2 | -0.96 | -0.62 | -1.64% | 0.35% | 2.8% |
| 5 | -0.91 | -0.59 | -1.54% | 0.30% | 2.4% |
| 10 | -0.87 | -0.57 | -1.47% | 0.27% | 2.1% |
| 20 | -0.85 | -0.55 | -1.41% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.14 | -0.16 | -0.17 | -0.17 | -0.16 | -0.16 | -0.17 | -0.17 | -0.17 | -0.17 | -0.18 | -0.17 | -0.16 | -0.16 | -0.17 | -0.18 | -0.19 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | 1.18 | 0.89 |
| 2013 | -0.36 | -1.20 | -1.56 |
| 2014 | -0.04 | -0.76 | -1.09 |
| 2015 | -0.13 | -0.24 | -0.55 |
| 2016 | -0.49 | -1.76 | -2.05 |
| 2017 | 0.16 | -0.34 | -0.62 |
| 2018 | 0.16 | 0.50 | 0.26 |
| 2019 | -0.29 | -1.67 | -1.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.21 | 0.28 |
