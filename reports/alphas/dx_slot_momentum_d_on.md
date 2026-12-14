# dx_slot_momentum_d_on

Diagnostic: t-stat of the on slot's returns over 231 sessions, skipping 21.

Family D, catalogue idea M1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.39% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.14 | -0.03 | 0.04 | 0.09 | 0.71 | -0.04 | 0.35 | -0.01 | -0.18 | -0.20 | -0.22 | -0.19 | 0.19 | 0.56 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.03 | -0.95% | 0.77% | 6.1% |
| 2 | -0.32 | 0.02 | -0.64% | 0.43% | 3.4% |
| 5 | -0.32 | -0.03 | -0.65% | 0.34% | 2.7% |
| 10 | -0.34 | -0.06 | -0.68% | 0.30% | 2.4% |
| 20 | -0.34 | -0.07 | -0.66% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.40 | 0.39 | 0.38 | 0.38 | 0.37 | 0.37 | 0.36 | 0.35 | 0.35 | 0.34 | 0.35 | 0.34 | 0.33 | 0.32 | 0.29 | 0.29 | 0.28 | 0.27 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | -0.87 | -1.28 |
| 2013 | 0.19 | -0.06 | -0.49 |
| 2014 | 0.74 | 1.38 | 0.95 |
| 2015 | 1.65 | 1.52 | 1.27 |
| 2016 | -0.12 | -1.86 | -2.15 |
| 2017 | 0.93 | 0.69 | 0.33 |
| 2018 | 0.02 | -0.10 | -0.48 |
| 2019 | -0.11 | -0.55 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.56 | 0.49 |
