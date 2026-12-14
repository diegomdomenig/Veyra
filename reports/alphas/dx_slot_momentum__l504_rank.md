# dx_slot_momentum__l504_rank

t-stat of 10:00-15:30 returns minus t-stat of 15:30->close returns over L-21 sessions, skipping 21 (slot momentum) [L=504, rank].

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **0.42** |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.29% |
| long leg / short leg excess return a year | 0.58% / 0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.35 | 0.14 | -0.03 | -0.17 | -0.04 | 0.09 | -0.11 | 0.20 | 0.08 | 0.07 | 0.26 | 0.17 | -0.16 | 0.24 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.68 | 0.22% | 0.65% | 5.2% |
| 2 | 0.37 | 0.74 | 0.60% | 0.35% | 2.8% |
| 5 | 0.40 | 0.73 | 0.65% | 0.29% | 2.3% |
| 10 | 0.41 | 0.72 | 0.66% | 0.26% | 2.0% |
| 20 | 0.42 | 0.73 | 0.68% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.29 | 0.28 | 0.28 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | -0.31 | -0.57 |
| 2013 | 0.68 | 1.69 | 1.37 |
| 2014 | 0.46 | 0.78 | 0.40 |
| 2015 | -0.09 | -0.63 | -0.91 |
| 2016 | 0.57 | 2.55 | 2.30 |
| 2017 | -0.05 | 0.18 | -0.21 |
| 2018 | 0.00 | -0.00 | -0.36 |
| 2019 | 0.55 | 1.24 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.22 | 0.20 |
