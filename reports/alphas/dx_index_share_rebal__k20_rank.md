# dx_index_share_rebal__k20_rank

Quarterly index share-count rebalance: expected passive trade (share change since the last rebalance x passive 13F share x mcap / 21-session dollar volume), long over the 20 sessions before the third Friday of Mar/Jun/Sep/Dec, short the 20 after [k=20, rank].

Family D, catalogue idea F3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 9.0% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year | 1.32% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.07 | 0.08 | -0.03 | -0.09 | -0.18 | 0.07 | -0.10 | 0.06 | 0.07 | 0.10 | 0.15 | 0.09 | -0.04 | 0.06 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.46 | -0.74% | 1.18% | 9.4% |
| 2 | -0.35 | 0.47 | -0.65% | 1.26% | 10.0% |
| 5 | -0.22 | 0.60 | -0.37% | 1.14% | 9.0% |
| 10 | -0.41 | 0.42 | -0.71% | 1.17% | 9.3% |
| 20 | -0.46 | 0.31 | -0.81% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.18 | 0.18 | 0.17 | 0.19 | 0.17 | 0.11 | 0.14 | 0.20 | 0.24 | 0.26 | 0.23 | 0.24 | 0.25 | 0.20 | 0.23 | 0.16 | 0.21 | 0.15 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.00 | -0.17 | -1.18 |
| 2013 | 0.06 | 1.30 | 0.04 |
| 2014 | 0.57 | 1.64 | 0.44 |
| 2015 | 0.96 | 0.59 | -0.12 |
| 2016 | 0.77 | 1.88 | 1.18 |
| 2017 | -0.23 | -0.27 | -1.19 |
| 2018 | 0.04 | 1.61 | 0.86 |
| 2019 | 0.13 | -1.17 | -1.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.38 | 0.45 |
