# rx_comp_xsic_leadlag_1d

Named competitors in another 2-digit SIC (10-K): today's mean residual return of the cross-industry firms i names (propagation, 1 day).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.67 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -1.16 |
| Sharpe, net of the cost model ($100M) | -2.21 |
| annual return, net of 5 bps | -2.09% |
| daily turnover | 24.0% |
| cost-model cost a year | 6.02% |
| long leg / short leg excess return a year | 1.48% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | -0.01 | 0.01 | 0.07 | -0.00 | 0.15 | 0.13 | 0.07 | 0.04 | -0.10 | -0.13 | -0.05 | -0.09 | 0.13 | 0.07 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.93 | 1.21 | -14.38% | 17.06% | 135.4% |
| 2 | -2.92 | 0.90 | -6.32% | 8.02% | 63.7% |
| 5 | -1.85 | 0.80 | -4.02% | 5.51% | 43.7% |
| 10 | -1.29 | 0.66 | -2.87% | 4.08% | 32.4% |
| 20 | -0.91 | 0.52 | -2.09% | 3.03% | 24.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | -0.04 | -0.20 | 0.00 | 0.35 | -0.18 | -0.18 | 0.14 | -0.04 | 0.06 | 0.09 | -0.16 | 0.03 | -0.05 | 0.17 | 0.14 | 0.16 | 0.03 | -0.10 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.32 | -0.15 | -1.61 |
| 2013 | 0.81 | -0.59 | -2.25 |
| 2014 | 0.74 | -0.35 | -1.91 |
| 2015 | 0.22 | 1.47 | 0.03 |
| 2016 | 1.21 | 1.34 | 0.11 |
| 2017 | 0.52 | -0.86 | -2.34 |
| 2018 | 0.08 | 1.16 | -0.09 |
| 2019 | 0.38 | 1.81 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.47 | 0.33 |
