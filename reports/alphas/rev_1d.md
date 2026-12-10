# rev_1d

Minus today's return (baseline daily reversal).

Family A, catalogue idea A; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 4.47 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 28.5% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year | 1.05% / 0.94% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.33 | 0.08 | -0.06 | -0.03 | -0.53 | -0.52 | -0.26 | -0.14 | 0.19 | 0.58 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.01 | 1.04 | -14.84% | 17.17% | 136.2% |
| 2 | -2.48 | 1.34 | -6.65% | 10.00% | 79.4% |
| 5 | -1.22 | 1.29 | -3.43% | 6.80% | 54.0% |
| 10 | -0.70 | 1.05 | -2.08% | 4.95% | 39.3% |
| 20 | -0.57 | 0.60 | -1.86% | 3.59% | 28.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.14 | 0.03 | 0.12 | -0.14 | -0.02 | 0.09 | 0.11 | 0.04 | -0.12 | 0.01 | 0.22 | 0.02 | 0.03 | -0.25 | -0.24 | 0.08 | 0.16 | -0.11 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | 2.32 | 0.97 |
| 2013 | 0.71 | 1.03 | -0.41 |
| 2014 | 1.33 | -0.64 | -1.69 |
| 2015 | 1.54 | -0.52 | -1.49 |
| 2016 | 1.02 | 1.70 | 0.57 |
| 2017 | 0.85 | 0.61 | -0.74 |
| 2018 | 0.83 | -0.25 | -1.38 |
| 2019 | 0.88 | 1.17 | 0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 1.07 | 1.36 |
