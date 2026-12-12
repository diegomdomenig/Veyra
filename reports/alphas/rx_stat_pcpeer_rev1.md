# rx_stat_pcpeer_rev1

Residual-correlation peers (top 10 by PCA-residual corr): minus own 1d return minus the peers' mean 1d return (revert).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 2.63 |
| IC t-stat (Newey-West, 10 lags) | 5.71 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, best half-life | 1.02 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 28.8% |
| cost-model cost a year | 5.50% |
| long leg / short leg excess return a year | 1.07% / 1.43% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.32 | 0.07 | -0.12 | -0.06 | 0.10 | -0.46 | -0.50 | -0.22 | -0.14 | 0.14 | 0.25 | 0.16 | 0.24 | -0.08 | 0.54 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.38 | 1.28 | -14.83% | 16.85% | 133.7% |
| 2 | -3.47 | 1.56 | -7.05% | 9.99% | 79.3% |
| 5 | -1.73 | 1.60 | -3.68% | 6.84% | 54.3% |
| 10 | -0.92 | 1.42 | -2.07% | 5.00% | 39.7% |
| 20 | -0.56 | 1.02 | -1.37% | 3.63% | 28.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.07 | 0.05 | 0.11 | -0.11 | -0.05 | 0.09 | 0.07 | 0.10 | -0.05 | 0.04 | 0.14 | 0.04 | 0.03 | -0.19 | -0.06 | 0.08 | 0.18 | -0.12 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 2.21 | 0.54 |
| 2013 | 0.96 | 1.60 | -0.33 |
| 2014 | 1.48 | -0.09 | -1.52 |
| 2015 | 1.19 | 0.53 | -0.79 |
| 2016 | 0.62 | 2.34 | 0.71 |
| 2017 | 0.54 | 0.89 | -1.03 |
| 2018 | 0.66 | 0.11 | -1.45 |
| 2019 | 0.79 | 0.95 | -0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 1.01 | 1.18 |
