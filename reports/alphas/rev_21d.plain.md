# rev_21d.plain

Minus the 21-session return (classic 1-month reversal).

Family A, catalogue idea A; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 13.5% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year | 1.48% / 1.29% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.43 | 0.17 | -0.09 | -0.01 | -0.26 | -0.45 | -0.11 | -0.14 | 0.10 | 0.37 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.78 | -1.07% | 3.56% | 28.3% |
| 2 | 0.23 | 0.77 | 0.82% | 1.70% | 13.5% |
| 5 | 0.19 | 0.60 | 0.70% | 1.25% | 9.9% |
| 10 | 0.04 | 0.36 | 0.16% | 1.00% | 7.9% |
| 20 | -0.08 | 0.16 | -0.36% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.29 | 0.22 | 0.18 | 0.17 | 0.12 | 0.14 | 0.07 | 0.08 | 0.03 | -0.01 | -0.04 | -0.09 | -0.16 | -0.17 | -0.24 | -0.20 | -0.23 | -0.28 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | 1.57 | 0.92 |
| 2013 | 0.59 | 1.29 | 0.49 |
| 2014 | 0.30 | -0.51 | -1.00 |
| 2015 | -0.69 | -0.32 | -0.79 |
| 2016 | 1.77 | 1.68 | 1.27 |
| 2017 | 0.50 | 1.11 | 0.27 |
| 2018 | -0.06 | -0.21 | -0.81 |
| 2019 | 1.34 | 1.89 | 1.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.29 | 0.62 |
