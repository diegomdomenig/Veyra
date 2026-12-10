# rev_on_5d.barra

Minus the 5-session overnight return (expected weak).

Family A, catalogue idea A1; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.95** |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 12.2% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year | 0.33% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | -0.21 | -0.03 | -0.05 | -0.18 | 0.08 | -0.09 | 0.07 | 0.15 | 0.09 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.62 | -0.40 | -8.27% | 7.43% | 59.0% |
| 2 | -3.14 | -0.16 | -4.52% | 4.04% | 32.1% |
| 5 | -2.14 | -0.07 | -3.18% | 2.82% | 22.4% |
| 10 | -1.48 | 0.04 | -2.28% | 2.08% | 16.5% |
| 20 | -0.95 | 0.17 | -1.52% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | 0.02 | -0.01 | -0.04 | -0.06 | -0.09 | -0.09 | -0.07 | -0.04 | -0.20 | -0.20 | -0.18 | -0.22 | -0.26 | -0.01 | 0.02 | 0.17 | 0.20 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | 1.33 | 0.26 |
| 2013 | 0.26 | -2.09 | -3.45 |
| 2014 | 0.14 | 0.53 | -0.68 |
| 2015 | -0.14 | -1.83 | -2.91 |
| 2016 | 0.42 | 1.11 | 0.12 |
| 2017 | -0.01 | -0.02 | -1.16 |
| 2018 | 0.33 | 1.81 | 0.65 |
| 2019 | -0.39 | 0.04 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.14 | 0.07 |
