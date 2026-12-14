# dx_index_share_rebal__k5_rank

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 5 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 5 after [k=5, rank].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 7.9% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year | 1.29% / -0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.17 | 0.09 | -0.07 | -0.13 | -0.44 | 0.02 | -0.28 | 0.04 | 0.22 | 0.19 | 0.36 | 0.21 | -0.18 | 0.33 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.33 | -0.68% | 0.84% | 6.6% |
| 2 | -0.55 | -0.22 | -2.89% | 1.46% | 11.6% |
| 5 | -0.53 | 0.20 | -1.01% | 1.14% | 9.0% |
| 10 | -0.31 | 0.43 | -0.52% | 0.98% | 7.8% |
| 20 | -0.20 | 0.52 | -0.35% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.06 | -0.05 | -0.23 | -0.12 | -0.17 | -0.07 | -0.07 | 0.05 | 0.12 | 0.15 | 0.11 | 0.13 | 0.06 | -0.29 | -0.11 | -0.15 | 0.02 | 0.02 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | -0.03 | -0.95 |
| 2013 | 0.28 | 0.58 | -0.41 |
| 2014 | 0.92 | 0.17 | -0.89 |
| 2015 | 2.68 | -0.58 | -1.20 |
| 2016 | 1.02 | 3.30 | 2.65 |
| 2017 | 0.39 | -0.12 | -0.91 |
| 2018 | -3.31 | -0.14 | -0.77 |
| 2019 | 1.71 | 0.55 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.74 | 0.40 |
