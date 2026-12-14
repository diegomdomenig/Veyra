# dx_slot_momentum_d_late30

Diagnostic: t-stat of the late30 slot's returns over 231 sessions, skipping 21.

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.28% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.26 | -0.04 | -0.01 | 0.11 | 0.48 | -0.03 | 0.27 | -0.08 | -0.16 | -0.22 | -0.31 | -0.28 | 0.19 | 0.38 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.38 | -1.72% | 0.81% | 6.4% |
| 2 | -0.81 | -0.43 | -1.42% | 0.42% | 3.4% |
| 5 | -0.83 | -0.49 | -1.45% | 0.33% | 2.7% |
| 10 | -0.88 | -0.57 | -1.54% | 0.29% | 2.3% |
| 20 | -0.95 | -0.65 | -1.65% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.11 | -0.12 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.16 | -0.16 | -0.15 | -0.16 | -0.17 | -0.19 | -0.19 | -0.19 | -0.19 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.30 | 0.01 | -0.41 |
| 2013 | -0.33 | -0.99 | -1.56 |
| 2014 | -0.58 | -1.68 | -2.14 |
| 2015 | 0.36 | 0.72 | 0.38 |
| 2016 | -0.25 | -1.17 | -1.50 |
| 2017 | 0.08 | -0.09 | -0.56 |
| 2018 | 0.52 | 0.62 | 0.22 |
| 2019 | -0.27 | -1.03 | -1.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | 0.29 | -0.10 |
