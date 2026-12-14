# dx_index_share_rebal__k5_z

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 5 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 5 after [k=5, z].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year | 0.68% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 16% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | -0.15 | 0.07 | -0.06 | -0.11 | -0.35 | 0.05 | -0.26 | 0.03 | 0.19 | 0.14 | 0.30 | 0.16 | -0.17 | 0.24 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.29 | -0.67% | 0.84% | 6.7% |
| 2 | -0.66 | 0.01 | -1.26% | 1.02% | 8.1% |
| 5 | -0.52 | 0.13 | -1.01% | 1.02% | 8.1% |
| 10 | -0.43 | 0.18 | -0.87% | 0.99% | 7.8% |
| 20 | -0.37 | 0.20 | -0.81% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | -0.05 | 0.04 | -0.03 | -0.15 | 0.14 | 0.19 | 0.13 | 0.07 | 0.08 | -0.16 | -0.16 | -0.07 | 0.05 | -0.01 | 0.23 | 0.05 | 0.06 | -0.12 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 0.61 | -0.18 |
| 2013 | -0.07 | 1.03 | 0.34 |
| 2014 | 0.80 | -1.02 | -1.81 |
| 2015 | 1.51 | 0.18 | -0.35 |
| 2016 | 0.46 | 2.76 | 2.18 |
| 2017 | 0.13 | -1.11 | -1.58 |
| 2018 | -2.60 | -0.79 | -1.28 |
| 2019 | 1.41 | 0.21 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.63 | 0.27 |
