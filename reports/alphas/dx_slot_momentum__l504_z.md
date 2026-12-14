# dx_slot_momentum__l504_z

t-stat of 10:00-15:30 returns minus t-stat of 15:30->close returns over L-21 sessions, skipping 21 (slot momentum) [L=504, z].

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.44** |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.30% |
| long leg / short leg excess return a year | 0.60% / 0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.35 | 0.13 | -0.02 | -0.17 | -0.04 | 0.08 | -0.12 | 0.21 | 0.07 | 0.07 | 0.26 | 0.17 | -0.15 | 0.24 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.66 | 0.26% | 0.65% | 5.1% |
| 2 | 0.37 | 0.72 | 0.65% | 0.36% | 2.8% |
| 5 | 0.41 | 0.72 | 0.71% | 0.29% | 2.3% |
| 10 | 0.42 | 0.71 | 0.73% | 0.26% | 2.1% |
| 20 | 0.44 | 0.72 | 0.75% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.22 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | -0.30 | -0.53 |
| 2013 | 0.60 | 1.87 | 1.58 |
| 2014 | 0.43 | 0.61 | 0.25 |
| 2015 | -0.14 | -0.52 | -0.77 |
| 2016 | 0.59 | 2.51 | 2.28 |
| 2017 | -0.06 | 0.27 | -0.10 |
| 2018 | -0.00 | 0.03 | -0.29 |
| 2019 | 0.53 | 1.00 | 0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.17 | 0.19 |
