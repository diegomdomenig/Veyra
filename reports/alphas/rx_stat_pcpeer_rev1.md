# rx_stat_pcpeer_rev1

Residual-correlation peers (top 10 by PCA-residual corr): minus own 1d return minus the peers' mean 1d return (revert).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 2.61 |
| IC t-stat (Newey-West, 10 lags) | 5.67 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, best half-life | 1.05 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.30% |
| daily turnover | 28.8% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year | 1.10% / 1.48% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.32 | 0.07 | -0.12 | -0.06 | 0.10 | -0.46 | -0.50 | -0.22 | -0.14 | 0.14 | 0.25 | 0.16 | 0.24 | -0.08 | 0.54 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.40 | 1.27 | -14.85% | 16.85% | 133.7% |
| 2 | -3.45 | 1.58 | -7.02% | 9.99% | 79.3% |
| 5 | -1.70 | 1.63 | -3.62% | 6.84% | 54.3% |
| 10 | -0.89 | 1.45 | -2.00% | 5.00% | 39.7% |
| 20 | -0.53 | 1.05 | -1.30% | 3.63% | 28.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.07 | 0.05 | 0.11 | -0.11 | -0.04 | 0.08 | 0.07 | 0.11 | -0.05 | 0.04 | 0.14 | 0.04 | 0.03 | -0.19 | -0.06 | 0.08 | 0.17 | -0.12 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | 2.21 | 0.54 |
| 2013 | 0.96 | 1.60 | -0.33 |
| 2014 | 1.48 | -0.09 | -1.52 |
| 2015 | 1.19 | 0.53 | -0.79 |
| 2016 | 0.63 | 2.49 | 0.85 |
| 2017 | 0.53 | 0.94 | -0.99 |
| 2018 | 0.62 | 0.14 | -1.42 |
| 2019 | 0.78 | 0.97 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 1.00 | 1.18 |
