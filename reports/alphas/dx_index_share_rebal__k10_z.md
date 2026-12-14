# dx_index_share_rebal__k10_z

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 10 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 10 after [k=10, z].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year | 0.68% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | -0.13 | 0.07 | -0.07 | -0.10 | -0.33 | 0.04 | -0.22 | 0.01 | 0.16 | 0.12 | 0.27 | 0.13 | -0.10 | 0.19 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.30 | -0.66% | 0.91% | 7.2% |
| 2 | -0.57 | 0.14 | -1.09% | 1.10% | 8.7% |
| 5 | -0.50 | 0.18 | -0.97% | 1.07% | 8.5% |
| 10 | -0.46 | 0.15 | -0.95% | 1.01% | 8.0% |
| 20 | -0.46 | 0.03 | -1.14% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.17 | 0.18 | 0.15 | 0.17 | 0.20 | 0.09 | 0.12 | 0.10 | 0.04 | 0.04 | -0.02 | 0.03 | 0.02 | 0.03 | 0.15 | 0.05 | 0.11 | 0.00 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 0.73 | -0.02 |
| 2013 | -0.50 | 1.18 | 0.41 |
| 2014 | 0.74 | -0.72 | -1.59 |
| 2015 | 1.75 | 0.27 | -0.17 |
| 2016 | 0.07 | 2.19 | 1.59 |
| 2017 | 0.34 | -1.03 | -1.69 |
| 2018 | -0.43 | -0.29 | -0.82 |
| 2019 | -0.37 | -1.04 | -1.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.35 | 0.44 |
