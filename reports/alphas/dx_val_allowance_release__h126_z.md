# dx_val_allowance_release__h126_z

Valuation-allowance release: minus the one-year change in the allowance against deferred tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h sessions after the 10-K [h=126, z].

Family D, catalogue idea FN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.83 |
| Sharpe, gross, best half-life | -0.27 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -2.29% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | 0.09% / -1.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 11% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.11 | 0.12 | -0.09 | -0.11 | -0.15 | -0.02 | -0.07 | 0.05 | 0.06 | 0.15 | 0.20 | 0.19 | -0.04 | 0.10 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.83 | -9.01% | 1.45% | 11.5% |
| 2 | -0.50 | -0.36 | -2.79% | 0.54% | 4.3% |
| 5 | -0.44 | -0.31 | -2.51% | 0.50% | 4.0% |
| 10 | -0.42 | -0.29 | -2.38% | 0.48% | 3.8% |
| 20 | -0.40 | -0.27 | -2.29% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.60 | -0.71 | -0.75 | -0.75 | -0.74 | -0.60 | -0.65 | -0.66 | -0.73 | -0.62 | -0.60 | -0.52 | -0.48 | -0.49 | -0.31 | -0.36 | -0.50 | -0.47 | -0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.84 | -0.01 | -0.13 |
| 2013 | -0.26 | -0.78 | -0.89 |
| 2014 | 0.32 | 1.90 | 1.75 |
| 2015 | -1.28 | -0.81 | -0.94 |
| 2016 | -0.11 | -0.16 | -0.26 |
| 2017 | -1.26 | -2.28 | -2.42 |
| 2018 | 0.17 | 0.52 | 0.36 |
| 2019 | 0.04 | -0.53 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.62 | -0.24 |
