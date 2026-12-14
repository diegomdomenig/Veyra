# dx_inst_persistence_flip__n2_z

Institutional demand: z of the last quarter's change in 13F ownership share minus z of the 2-quarter change before it [n=2, z].

Family D, catalogue idea O10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year | 0.63% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | 0.05 | -0.00 | -0.04 | 0.03 | 0.17 | -0.09 | 0.01 | 0.03 | -0.07 | -0.02 | -0.02 | -0.02 | -0.01 | 0.05 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.45 | -0.97% | 1.78% | 14.1% |
| 2 | -0.00 | 0.50 | -0.00% | 0.91% | 7.2% |
| 5 | 0.09 | 0.50 | 0.20% | 0.69% | 5.5% |
| 10 | 0.06 | 0.43 | 0.15% | 0.59% | 4.7% |
| 20 | 0.06 | 0.41 | 0.14% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.21 | 0.20 | 0.19 | 0.22 | 0.23 | 0.19 | 0.21 | 0.25 | 0.22 | 0.21 | 0.21 | 0.16 | 0.16 | 0.16 | 0.16 | 0.18 | 0.12 | 0.06 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.12 | -0.29 | -0.75 |
| 2013 | 0.26 | 0.73 | 0.25 |
| 2014 | 0.18 | 0.25 | -0.16 |
| 2015 | 0.13 | 1.26 | 0.92 |
| 2016 | 0.53 | 0.96 | 0.59 |
| 2017 | 0.10 | 0.11 | -0.32 |
| 2018 | 0.14 | -0.75 | -1.20 |
| 2019 | 0.63 | 1.39 | 0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.25 |
