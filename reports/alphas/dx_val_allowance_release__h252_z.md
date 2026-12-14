# dx_val_allowance_release__h252_z

Valuation-allowance release: minus the one-year change in the allowance against deferred tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h sessions after the 10-K [h=252, z].

Family D, catalogue idea FN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year | 1.17% / -1.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.13 | 0.14 | -0.09 | -0.12 | -0.18 | -0.01 | -0.09 | 0.06 | 0.07 | 0.18 | 0.24 | 0.21 | -0.05 | 0.14 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | -0.06 | -1.26% | 0.64% | 5.1% |
| 2 | -0.19 | -0.06 | -1.12% | 0.50% | 4.0% |
| 5 | -0.20 | -0.08 | -1.18% | 0.48% | 3.8% |
| 10 | -0.21 | -0.09 | -1.24% | 0.47% | 3.7% |
| 20 | -0.24 | -0.11 | -1.38% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.16 | -0.15 | -0.16 | -0.18 | -0.16 | -0.16 | -0.13 | -0.15 | -0.13 | -0.14 | -0.18 | -0.16 | -0.13 | -0.11 | -0.11 | -0.10 | -0.09 | -0.11 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.04 | 0.25 | 0.12 |
| 2013 | -0.32 | -0.90 | -1.02 |
| 2014 | 0.61 | 1.93 | 1.78 |
| 2015 | -0.79 | -0.58 | -0.70 |
| 2016 | 0.61 | 0.22 | 0.11 |
| 2017 | -0.66 | -2.31 | -2.45 |
| 2018 | 0.03 | 0.78 | 0.62 |
| 2019 | 0.18 | 0.23 | 0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.03 | -0.19 |
