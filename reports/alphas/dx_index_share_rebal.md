# dx_index_share_rebal

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 10 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 10 after [k=10, rank].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 8.7% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year | 1.17% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.12 | 0.08 | -0.06 | -0.10 | -0.30 | 0.03 | -0.20 | 0.05 | 0.16 | 0.16 | 0.26 | 0.15 | -0.11 | 0.17 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.31 | -0.69% | 0.90% | 7.1% |
| 2 | -0.53 | -0.12 | -2.22% | 1.46% | 11.6% |
| 5 | -0.37 | 0.43 | -0.66% | 1.17% | 9.3% |
| 10 | -0.34 | 0.44 | -0.59% | 1.09% | 8.7% |
| 20 | -0.35 | 0.40 | -0.64% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.20 | 0.13 | 0.11 | 0.22 | 0.16 | 0.01 | -0.01 | -0.01 | -0.03 | 0.04 | 0.02 | 0.11 | 0.10 | -0.08 | 0.09 | 0.08 | 0.19 | 0.12 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | -0.29 | -1.20 |
| 2013 | -0.16 | 1.36 | 0.10 |
| 2014 | 1.05 | 0.36 | -0.83 |
| 2015 | 1.75 | 0.08 | -0.62 |
| 2016 | 0.59 | 2.85 | 2.13 |
| 2017 | 0.18 | 0.00 | -0.88 |
| 2018 | -0.72 | 0.41 | -0.24 |
| 2019 | -0.38 | -1.03 | -1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.42 | 0.50 |
