# rev_on_5d

Minus the 5-session overnight return (expected weak).

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.66** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 11.6% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year | 0.38% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.18 | -0.10 | -0.01 | -0.08 | -0.05 | -0.60 | -0.16 | -0.29 | -0.04 | 0.22 | 0.24 | 0.24 | 0.23 | -0.15 | 0.45 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.30 | -0.18 | -7.68% | 7.10% | 56.4% |
| 2 | -2.29 | -0.00 | -4.23% | 3.98% | 31.6% |
| 5 | -1.45 | 0.12 | -2.80% | 2.79% | 22.1% |
| 10 | -0.96 | 0.15 | -1.98% | 2.04% | 16.2% |
| 20 | -0.66 | 0.10 | -1.49% | 1.46% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.04 | -0.02 | 0.00 | -0.02 | -0.03 | -0.07 | -0.06 | -0.05 | -0.03 | -0.25 | -0.27 | -0.27 | -0.27 | -0.32 | -0.00 | 0.06 | 0.17 | 0.15 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.11 | 2.16 | 1.16 |
| 2013 | 0.40 | -1.38 | -2.27 |
| 2014 | 0.21 | -0.40 | -1.25 |
| 2015 | -0.25 | -1.86 | -2.38 |
| 2016 | 0.45 | 1.90 | 1.15 |
| 2017 | 0.21 | 0.12 | -0.64 |
| 2018 | 0.54 | 1.22 | 0.40 |
| 2019 | -0.53 | 0.00 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.15 | 0.23 |
