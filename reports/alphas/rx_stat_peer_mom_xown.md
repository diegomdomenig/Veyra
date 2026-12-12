# rx_stat_peer_mom_xown

Correlation peers (top 10): peers' corr-weighted 12-1 momentum, residualised each day on the name's own 12-1 momentum (cross-sectional OLS) (propagate).

Family B, catalogue idea B4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.27** |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | 0.41% / 0.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | -0.00 | -0.06 | 0.06 | 0.10 | 0.14 | 0.02 | 0.25 | -0.06 | -0.13 | -0.13 | -0.22 | -0.15 | 0.11 | 0.14 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.62 | -0.51% | 1.42% | 11.2% |
| 2 | 0.18 | 0.69 | 0.34% | 0.71% | 5.6% |
| 5 | 0.27 | 0.68 | 0.51% | 0.52% | 4.2% |
| 10 | 0.23 | 0.59 | 0.43% | 0.43% | 3.4% |
| 20 | 0.16 | 0.48 | 0.31% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.28 | 0.28 | 0.30 | 0.30 | 0.32 | 0.31 | 0.30 | 0.30 | 0.31 | 0.29 | 0.27 | 0.27 | 0.26 | 0.25 | 0.23 | 0.24 | 0.20 | 0.18 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | 0.68 | 0.21 |
| 2013 | 0.17 | 0.23 | -0.23 |
| 2014 | 0.35 | 1.26 | 0.76 |
| 2015 | 0.37 | 1.64 | 1.29 |
| 2016 | -0.25 | -0.61 | -0.97 |
| 2017 | -0.14 | -0.82 | -1.26 |
| 2018 | 0.57 | 1.28 | 0.85 |
| 2019 | 1.01 | 1.72 | 1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.16 | 0.41 |
