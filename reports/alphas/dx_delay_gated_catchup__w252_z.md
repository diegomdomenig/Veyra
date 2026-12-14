# dx_delay_gated_catchup__w252_z

Conditioner K18: catch-up gap to the sector ETF today x (0.5 + rank of the SPY price delay over the previous W sessions) [W=252, z].

Family D, catalogue idea K18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.86** |
| Sharpe, net, traded one session later | -1.09 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -2.40% |
| daily turnover | 26.0% |
| cost-model cost a year | 6.09% |
| long leg / short leg excess return a year | 0.51% / 0.63% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.25 | 0.08 | -0.15 | -0.03 | 0.18 | -0.22 | -0.45 | -0.06 | -0.15 | 0.10 | 0.18 | 0.03 | 0.17 | -0.03 | 0.34 | -1.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.38 | 0.27 | -17.25% | 17.64% | 140.0% |
| 2 | -3.34 | 0.58 | -8.28% | 9.48% | 75.2% |
| 5 | -1.80 | 0.75 | -4.60% | 6.28% | 49.8% |
| 10 | -1.16 | 0.64 | -3.07% | 4.52% | 35.9% |
| 20 | -0.86 | 0.40 | -2.40% | 3.28% | 26.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.07 | 0.07 | -0.07 | -0.03 | -0.03 | 0.11 | 0.12 | 0.08 | 0.00 | 0.07 | 0.11 | 0.01 | -0.03 | -0.17 | -0.04 | 0.09 | 0.15 | -0.21 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | 1.00 | -0.25 |
| 2013 | -0.05 | 2.13 | 0.44 |
| 2014 | 0.42 | -0.54 | -1.82 |
| 2015 | 0.63 | -0.27 | -1.37 |
| 2016 | 0.04 | 1.34 | 0.21 |
| 2017 | -0.02 | 0.14 | -1.54 |
| 2018 | 0.36 | -0.41 | -1.57 |
| 2019 | 0.44 | 0.26 | -0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.19 | 0.50 |
