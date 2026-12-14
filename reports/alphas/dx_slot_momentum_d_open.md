# dx_slot_momentum_d_open

Diagnostic: t-stat of the open slot's returns over 231 sessions, skipping 21.

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 5.16 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 1.00 |
| **Sharpe, net of 5 bps/side** | **0.67** |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.63 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.83% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.01 | 0.04 | 0.06 | -0.03 | 0.62 | 0.03 | 0.22 | 0.04 | -0.22 | -0.18 | -0.06 | -0.17 | 0.03 | 0.42 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 1.07 | 0.62% | 0.91% | 7.3% |
| 2 | 0.61 | 1.04 | 1.00% | 0.46% | 3.6% |
| 5 | 0.66 | 1.02 | 1.09% | 0.35% | 2.8% |
| 10 | 0.67 | 1.00 | 1.10% | 0.30% | 2.4% |
| 20 | 0.65 | 0.97 | 1.07% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.57 | 0.55 | 0.56 | 0.58 | 0.58 | 0.58 | 0.59 | 0.58 | 0.58 | 0.57 | 0.57 | 0.57 | 0.57 | 0.57 | 0.58 | 0.57 | 0.57 | 0.57 | 0.56 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.73 | 1.03 | 0.69 |
| 2013 | 0.75 | 1.73 | 1.39 |
| 2014 | 0.33 | 1.85 | 1.45 |
| 2015 | 1.14 | 1.27 | 1.02 |
| 2016 | 0.17 | 0.16 | -0.16 |
| 2017 | 0.75 | 1.74 | 1.34 |
| 2018 | 0.60 | 1.17 | 0.84 |
| 2019 | 0.23 | -0.74 | -1.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.50 | 0.68 |
