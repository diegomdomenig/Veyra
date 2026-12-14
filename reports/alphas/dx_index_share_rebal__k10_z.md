# dx_index_share_rebal__k10_z

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 10 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 10 after [k=10, z].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 7.8% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year | 0.68% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.11 | 0.08 | -0.06 | -0.08 | -0.24 | 0.04 | -0.19 | -0.00 | 0.14 | 0.09 | 0.23 | 0.09 | -0.08 | 0.12 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.30 | -0.66% | 0.91% | 7.2% |
| 2 | -0.57 | 0.13 | -1.10% | 1.10% | 8.8% |
| 5 | -0.48 | 0.21 | -0.92% | 1.07% | 8.5% |
| 10 | -0.43 | 0.19 | -0.87% | 1.01% | 8.0% |
| 20 | -0.42 | 0.08 | -1.03% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.18 | 0.18 | 0.15 | 0.17 | 0.19 | 0.09 | 0.12 | 0.10 | 0.04 | 0.03 | -0.02 | 0.03 | 0.02 | 0.03 | 0.15 | 0.06 | 0.11 | 0.01 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 0.95 | 0.25 |
| 2013 | -0.49 | 1.25 | 0.65 |
| 2014 | 0.74 | -1.52 | -2.26 |
| 2015 | 1.77 | 0.35 | 0.02 |
| 2016 | 0.06 | 2.60 | 2.04 |
| 2017 | 0.34 | -1.33 | -1.91 |
| 2018 | -0.41 | -0.45 | -0.96 |
| 2019 | -0.38 | -1.18 | -1.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.36 | 0.45 |
