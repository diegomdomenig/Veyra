# dx_index_share_rebal__k20_z

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 20 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 20 after [k=20, z].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year | 0.74% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 63% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.07 | 0.06 | -0.04 | -0.05 | -0.15 | 0.05 | -0.13 | -0.00 | 0.10 | 0.06 | 0.16 | 0.04 | -0.03 | 0.06 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.43 | -0.62% | 1.12% | 8.9% |
| 2 | -0.52 | 0.23 | -1.00% | 1.19% | 9.4% |
| 5 | -0.46 | 0.24 | -0.89% | 1.11% | 8.8% |
| 10 | -0.39 | 0.24 | -0.80% | 1.03% | 8.2% |
| 20 | -0.39 | 0.17 | -0.84% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.23 | 0.22 | 0.22 | 0.22 | 0.19 | 0.21 | 0.18 | 0.19 | 0.19 | 0.19 | 0.21 | 0.16 | 0.21 | 0.27 | 0.12 | 0.19 | 0.09 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | 0.77 | 0.01 |
| 2013 | 0.01 | 1.67 | 1.01 |
| 2014 | 0.41 | -0.30 | -1.11 |
| 2015 | 1.33 | 0.67 | 0.31 |
| 2016 | 0.14 | 2.02 | 1.44 |
| 2017 | 0.06 | -0.95 | -1.63 |
| 2018 | 0.21 | -0.55 | -1.09 |
| 2019 | 0.01 | -1.85 | -2.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.36 | 0.44 |
