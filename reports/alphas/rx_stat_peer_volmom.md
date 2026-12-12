# rx_stat_peer_volmom

Correlation peers (top 10 by 252d return corr): corr-weighted mean of the peers' 12-1 momentum over their 252d volatility (propagate).

Family B, catalogue idea B4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.05 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.51** |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 1.43% / 1.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.10 | -0.01 | 0.03 | 0.04 | 0.81 | 0.02 | 0.37 | 0.07 | -0.24 | -0.26 | -0.27 | -0.26 | 0.17 | 0.72 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.75 | 1.03% | 1.35% | 10.7% |
| 2 | 0.50 | 0.76 | 1.77% | 0.68% | 5.4% |
| 5 | 0.51 | 0.72 | 1.85% | 0.50% | 4.0% |
| 10 | 0.47 | 0.65 | 1.69% | 0.41% | 3.2% |
| 20 | 0.39 | 0.55 | 1.43% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.97 | 0.95 | 0.99 | 1.00 | 0.99 | 0.98 | 0.97 | 0.96 | 0.97 | 0.95 | 0.94 | 0.95 | 0.93 | 0.89 | 0.87 | 0.88 | 0.85 | 0.84 | 0.82 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.03 | 0.90 | 0.61 |
| 2013 | 0.62 | 1.29 | 0.98 |
| 2014 | 0.71 | 0.95 | 0.62 |
| 2015 | 2.32 | 1.87 | 1.71 |
| 2016 | -0.52 | -0.90 | -1.09 |
| 2017 | 1.11 | 0.95 | 0.71 |
| 2018 | 1.33 | 0.81 | 0.61 |
| 2019 | 1.27 | 0.38 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 1.02 | 1.14 |
