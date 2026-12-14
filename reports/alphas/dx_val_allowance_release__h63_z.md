# dx_val_allowance_release__h63_z

Valuation-allowance release: minus the one-year change in the allowance against deferred tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h sessions after the 10-K [h=63, z].

Family D, catalogue idea FN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -2.20 |
| annual return, net of 5 bps | -3.47% |
| daily turnover | 20.5% |
| cost-model cost a year | 25.06% |
| long leg / short leg excess return a year | 1.47% / -1.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.04 | 0.03 | -0.03 | -0.02 | -0.09 | 0.01 | -0.02 | 0.01 | 0.04 | 0.06 | 0.11 | 0.05 | -0.02 | 0.02 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.06 | -3.47% | 2.58% | 20.5% |
| 2 | -0.62 | -0.47 | -3.44% | 0.56% | 4.5% |
| 5 | -0.56 | -0.43 | -3.22% | 0.51% | 4.1% |
| 10 | -0.54 | -0.41 | -3.11% | 0.49% | 3.9% |
| 20 | -0.53 | -0.40 | -3.12% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.55 | -0.76 | -0.65 | -0.75 | -0.72 | -0.55 | -0.31 | -0.57 | -0.66 | -0.77 | -0.62 | -0.62 | -0.76 | -0.63 | -0.59 | -0.60 | -0.62 | -0.55 | -0.54 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.68 | 0.37 | 0.10 |
| 2013 | -0.31 | -1.19 | -1.45 |
| 2014 | -0.12 | -0.36 | -0.68 |
| 2015 | 0.01 | 1.69 | 1.36 |
| 2016 | 0.10 | -0.20 | -0.43 |
| 2017 | -0.94 | -0.83 | -1.04 |
| 2018 | -0.03 | -0.34 | -0.51 |
| 2019 | -0.76 | -0.29 | -0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.55 | -2.35 |
