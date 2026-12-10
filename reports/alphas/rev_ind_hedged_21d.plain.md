# rev_ind_hedged_21d.plain

Within-industry 1-month reversal plus 1-month industry momentum (lambda = 1).

Family A, catalogue idea A2; neutralisation: market; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 6.3% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year | 0.29% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | -0.06 | -0.06 | 0.01 | -0.01 | 0.11 | 0.07 | -0.08 | 0.00 | 0.05 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.57 | -2.77% | 3.78% | 30.0% |
| 2 | -0.33 | 0.57 | -0.72% | 1.73% | 13.8% |
| 5 | -0.20 | 0.47 | -0.46% | 1.27% | 10.0% |
| 10 | -0.18 | 0.36 | -0.43% | 1.01% | 8.0% |
| 20 | -0.14 | 0.29 | -0.34% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.01 | 0.03 | -0.09 | -0.07 | 0.02 | 0.03 | 0.05 | 0.04 | 0.03 | -0.02 | -0.02 | -0.03 | -0.08 | -0.10 | -0.10 | -0.11 | -0.03 | 0.02 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.81 | 1.35 | 0.88 |
| 2013 | 1.21 | 2.10 | 1.56 |
| 2014 | -0.02 | 1.38 | 1.03 |
| 2015 | -1.01 | -1.29 | -1.69 |
| 2016 | -0.19 | 0.62 | 0.24 |
| 2017 | -0.02 | -0.54 | -0.95 |
| 2018 | 0.02 | -1.32 | -1.80 |
| 2019 | -0.22 | 0.18 | -0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.13 | 0.16 |
