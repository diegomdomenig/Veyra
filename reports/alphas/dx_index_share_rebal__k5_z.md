# dx_index_share_rebal__k5_z

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 5 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 5 after [k=5, z].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year | 0.50% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 16% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.15 | 0.06 | -0.06 | -0.11 | -0.35 | 0.04 | -0.26 | 0.03 | 0.19 | 0.14 | 0.30 | 0.16 | -0.16 | 0.24 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | 0.28 | -0.68% | 0.84% | 6.7% |
| 2 | -0.67 | -0.01 | -1.30% | 1.02% | 8.1% |
| 5 | -0.54 | 0.10 | -1.07% | 1.02% | 8.1% |
| 10 | -0.48 | 0.12 | -0.99% | 0.99% | 7.8% |
| 20 | -0.44 | 0.12 | -0.97% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.06 | 0.04 | -0.03 | -0.15 | 0.17 | 0.20 | 0.13 | 0.07 | 0.08 | -0.15 | -0.15 | -0.07 | 0.05 | -0.01 | 0.22 | 0.04 | 0.05 | -0.14 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 0.47 | -0.30 |
| 2013 | -0.08 | 1.04 | 0.36 |
| 2014 | 0.78 | -1.49 | -2.23 |
| 2015 | 1.47 | 0.05 | -0.45 |
| 2016 | 0.46 | 2.75 | 2.17 |
| 2017 | 0.09 | -1.18 | -1.65 |
| 2018 | -2.62 | -0.72 | -1.21 |
| 2019 | 1.41 | 0.19 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.61 | 0.25 |
