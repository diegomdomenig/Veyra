# rx_comp_leadlag_1d

Named-competitor graph (10-K): today's mean market-residual return of the firms i names as competitors (propagation, 1 day).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-1.25** |
| Sharpe, net, traded one session later | -1.56 |
| Sharpe, net of the cost model ($100M) | -2.52 |
| annual return, net of 5 bps | -2.81% |
| daily turnover | 25.4% |
| cost-model cost a year | 6.04% |
| long leg / short leg excess return a year | 1.37% / -0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.01 | 0.08 | 0.05 | -0.02 | 0.23 | 0.21 | 0.08 | 0.03 | -0.10 | -0.14 | -0.07 | -0.13 | 0.12 | 0.12 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.94 | 1.44 | -14.02% | 17.17% | 136.3% |
| 2 | -3.47 | 0.65 | -7.64% | 8.83% | 70.1% |
| 5 | -2.49 | 0.35 | -5.48% | 6.00% | 47.6% |
| 10 | -1.86 | 0.25 | -4.08% | 4.37% | 34.7% |
| 20 | -1.25 | 0.29 | -2.81% | 3.20% | 25.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | -0.17 | -0.16 | -0.23 | 0.22 | -0.25 | -0.15 | -0.02 | 0.06 | 0.08 | -0.04 | -0.02 | 0.10 | -0.16 | 0.02 | 0.08 | 0.11 | 0.02 | 0.08 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 0.08 | -1.65 |
| 2013 | 1.18 | 1.15 | -0.69 |
| 2014 | 0.76 | -0.40 | -1.93 |
| 2015 | 0.13 | 0.43 | -0.95 |
| 2016 | 0.55 | 0.15 | -1.19 |
| 2017 | 0.76 | 0.73 | -0.87 |
| 2018 | -0.17 | 0.13 | -1.35 |
| 2019 | 0.37 | 0.18 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.29 | 0.25 |
