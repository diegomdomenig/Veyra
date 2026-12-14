# rx_stat_pcpeer_ou

Residual-correlation peers: minus the OU s-score (60d AR(1), half-life <= 10) of the PCA residual hedged on the peers' mean residual (126d beta) (revert).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 0.48% / 0.29% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.19 | -0.06 | -0.06 | -0.02 | 0.06 | -0.57 | -0.13 | -0.20 | -0.14 | 0.21 | 0.20 | 0.16 | 0.18 | -0.08 | 0.40 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | 0.94 | -4.41% | 5.71% | 45.3% |
| 2 | -0.42 | 0.56 | -0.62% | 1.21% | 9.6% |
| 5 | -0.20 | 0.56 | -0.30% | 0.90% | 7.1% |
| 10 | -0.08 | 0.56 | -0.12% | 0.74% | 5.8% |
| 20 | -0.07 | 0.46 | -0.11% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.16 | 0.22 | 0.27 | 0.17 | 0.25 | 0.18 | 0.14 | 0.06 | 0.06 | 0.03 | -0.02 | -0.03 | 0.06 | 0.02 | 0.09 | 0.07 | -0.01 | -0.09 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 1.94 | 1.48 |
| 2013 | 0.40 | 1.02 | 0.37 |
| 2014 | 0.17 | 0.63 | 0.01 |
| 2015 | 0.11 | -0.13 | -0.67 |
| 2016 | 0.08 | 1.40 | 0.87 |
| 2017 | 0.40 | -0.98 | -1.55 |
| 2018 | -0.08 | -0.62 | -1.07 |
| 2019 | 0.48 | 0.41 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.04 | 0.31 |
