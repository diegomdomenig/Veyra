# dx_slot_momentum_d_auct

Diagnostic: t-stat of the auct slot's returns over 231 sessions, skipping 21.

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, best half-life | -0.52 |
| **Sharpe, net of 5 bps/side** | **-0.97** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | -0.56% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.11 | -0.03 | -0.04 | 0.17 | 0.03 | -0.06 | 0.05 | -0.07 | 0.01 | -0.07 | -0.09 | -0.07 | 0.06 | 0.06 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | -0.63 | -1.81% | 0.85% | 6.7% |
| 2 | -1.21 | -0.59 | -1.36% | 0.45% | 3.5% |
| 5 | -1.12 | -0.59 | -1.25% | 0.35% | 2.7% |
| 10 | -1.05 | -0.56 | -1.17% | 0.30% | 2.4% |
| 20 | -0.97 | -0.52 | -1.10% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.08 | -0.08 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.08 | -0.09 | -0.11 | -0.11 | -0.11 | -0.10 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | 0.14 | -0.30 |
| 2013 | -0.09 | -0.89 | -1.35 |
| 2014 | 0.08 | -0.74 | -1.19 |
| 2015 | -0.09 | 0.98 | 0.55 |
| 2016 | -0.29 | -2.31 | -2.77 |
| 2017 | -0.17 | -1.01 | -1.50 |
| 2018 | -0.01 | 0.18 | -0.31 |
| 2019 | 0.02 | -0.60 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.13 | -0.11 |
