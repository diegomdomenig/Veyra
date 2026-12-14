# dx_ftd_constraint__n10_z

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 10-session mean [n=10, z].

Family D, catalogue idea S7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.10 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **0.41** |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.29% / 1.55% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.14 | 0.22 | 0.09 | -0.36 | 0.10 | -0.02 | 0.13 | 0.15 | -0.02 | -0.02 | 0.19 | -0.01 | -0.00 | 0.24 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.39 | -0.71% | 1.43% | 11.3% |
| 2 | -0.03 | 0.53 | -0.08% | 1.15% | 9.1% |
| 5 | 0.21 | 0.67 | 0.52% | 0.90% | 7.2% |
| 10 | 0.35 | 0.72 | 0.89% | 0.70% | 5.6% |
| 20 | 0.41 | 0.71 | 1.07% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.16 | -0.17 | -0.17 | -0.17 | -0.16 | -0.15 | -0.13 | -0.12 | -0.11 | -0.10 | -0.10 | -0.11 | -0.14 | -0.15 | -0.16 | -0.16 | -0.17 | -0.15 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.64 | -0.19 | -0.44 |
| 2013 | -0.28 | -0.36 | -0.67 |
| 2014 | -0.20 | 2.69 | 2.40 |
| 2015 | -0.19 | 2.12 | 1.81 |
| 2016 | 0.45 | -0.16 | -0.43 |
| 2017 | 0.11 | 0.81 | 0.50 |
| 2018 | -0.64 | 0.01 | -0.38 |
| 2019 | 0.01 | 0.83 | 0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.10 | -0.01 |
