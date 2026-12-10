# rev_1d

Minus today's return (baseline daily reversal).

Family A, catalogue idea A; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 4.51 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.81% |
| daily turnover | 28.5% |
| cost-model cost a year | 5.97% |
| long leg / short leg excess return a year | 1.08% / 0.95% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.31 | 0.05 | -0.12 | -0.06 | 0.12 | -0.50 | -0.51 | -0.20 | -0.15 | 0.15 | 0.25 | 0.16 | 0.24 | -0.09 | 0.59 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.01 | 1.05 | -14.83% | 17.17% | 136.2% |
| 2 | -2.47 | 1.34 | -6.64% | 10.00% | 79.4% |
| 5 | -1.22 | 1.30 | -3.40% | 6.80% | 54.0% |
| 10 | -0.69 | 1.07 | -2.05% | 4.95% | 39.3% |
| 20 | -0.56 | 0.62 | -1.81% | 3.59% | 28.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.14 | 0.03 | 0.12 | -0.14 | -0.02 | 0.10 | 0.10 | 0.04 | -0.12 | 0.02 | 0.22 | 0.03 | 0.04 | -0.25 | -0.24 | 0.08 | 0.17 | -0.12 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | 2.26 | 0.92 |
| 2013 | 0.68 | 0.99 | -0.44 |
| 2014 | 1.33 | -0.62 | -1.68 |
| 2015 | 1.54 | -0.47 | -1.45 |
| 2016 | 1.02 | 1.68 | 0.54 |
| 2017 | 0.86 | 0.70 | -0.68 |
| 2018 | 0.87 | -0.17 | -1.31 |
| 2019 | 0.91 | 1.18 | -0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 1.07 | 1.38 |
