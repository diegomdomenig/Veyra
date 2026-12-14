# dx_dso_shock__h126_z

DSO shock: minus the relative change of days sales outstanding (receivables / quarterly revenue x 91) against the same quarter a year earlier, held h sessions after the filing [h=126, z].

Family D, catalogue idea FN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year | -0.41% / 0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 53% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.00 | -0.03 | 0.09 | -0.02 | -0.00 | 0.03 | -0.06 | 0.00 | -0.01 | -0.08 | 0.04 | -0.03 | 0.08 | 0.03 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.13 | -0.56% | 0.61% | 4.8% |
| 2 | -0.24 | 0.07 | -0.56% | 0.46% | 3.7% |
| 5 | -0.29 | -0.00 | -0.68% | 0.42% | 3.4% |
| 10 | -0.32 | -0.04 | -0.74% | 0.39% | 3.1% |
| 20 | -0.30 | -0.04 | -0.71% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.16 | 0.17 | 0.15 | 0.15 | 0.14 | 0.14 | 0.12 | 0.12 | 0.10 | 0.08 | 0.07 | 0.06 | 0.04 | 0.01 | -0.01 | -0.01 | -0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 0.93 | 0.57 |
| 2013 | 0.60 | 1.56 | 1.17 |
| 2014 | 0.11 | 0.36 | 0.03 |
| 2015 | -0.05 | -0.97 | -1.31 |
| 2016 | 0.59 | 0.59 | 0.22 |
| 2017 | -0.13 | -1.45 | -1.85 |
| 2018 | 0.46 | -0.46 | -0.81 |
| 2019 | -0.22 | 0.59 | 0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.15 | 0.20 |
