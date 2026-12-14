# dx_slot_momentum__l126_rank

t-stat of 10:00-15:30 returns minus t-stat of 15:30->close returns over L-21 sessions, skipping 21 (slot momentum) [L=126, rank].

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.66% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | -0.22 | 0.08 | 0.03 | -0.11 | 0.06 | 0.10 | -0.04 | 0.17 | -0.06 | -0.01 | 0.11 | 0.06 | -0.09 | 0.12 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.57 | -0.88% | 1.46% | 11.6% |
| 2 | -0.05 | 0.59 | -0.07% | 0.68% | 5.4% |
| 5 | 0.10 | 0.61 | 0.15% | 0.49% | 3.9% |
| 10 | 0.17 | 0.61 | 0.25% | 0.40% | 3.2% |
| 20 | 0.23 | 0.63 | 0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.30 | 0.31 | 0.33 | 0.33 | 0.33 | 0.34 | 0.35 | 0.35 | 0.35 | 0.36 | 0.36 | 0.34 | 0.33 | 0.33 | 0.32 | 0.32 | 0.30 | 0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | -0.11 | -0.43 |
| 2013 | 0.32 | 0.47 | -0.05 |
| 2014 | 0.74 | 1.45 | 1.03 |
| 2015 | 0.02 | -0.15 | -0.48 |
| 2016 | 0.28 | 1.24 | 0.83 |
| 2017 | 0.19 | 0.97 | 0.48 |
| 2018 | 0.27 | 0.44 | 0.03 |
| 2019 | 0.24 | 1.18 | 0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.18 | 0.29 |
