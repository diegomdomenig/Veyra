# rx_stat_peer_mom

Correlation peers (top 10 by 252d return corr): corr-weighted mean of the peers' 12-1 momentum (propagate).

Family B, catalogue idea B4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **0.54** |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.50 |
| annual return, net of 5 bps | 2.07% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 1.51% / 1.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.13 | -0.03 | 0.05 | 0.07 | 0.83 | 0.02 | 0.37 | 0.04 | -0.25 | -0.28 | -0.30 | -0.30 | 0.18 | 0.76 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.79 | 1.36% | 1.37% | 10.9% |
| 2 | 0.54 | 0.79 | 2.04% | 0.69% | 5.5% |
| 5 | 0.54 | 0.74 | 2.07% | 0.51% | 4.0% |
| 10 | 0.48 | 0.66 | 1.86% | 0.42% | 3.3% |
| 20 | 0.40 | 0.55 | 1.55% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 1.00 | 0.97 | 1.00 | 0.99 | 1.00 | 0.99 | 0.98 | 0.96 | 0.98 | 0.94 | 0.92 | 0.93 | 0.91 | 0.87 | 0.85 | 0.86 | 0.83 | 0.82 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.04 | 1.05 | 0.76 |
| 2013 | 0.77 | 1.18 | 0.87 |
| 2014 | 0.91 | 1.29 | 0.99 |
| 2015 | 2.29 | 1.82 | 1.68 |
| 2016 | -0.30 | -0.74 | -0.94 |
| 2017 | 0.79 | 0.38 | 0.15 |
| 2018 | 1.41 | 0.83 | 0.63 |
| 2019 | 1.31 | 0.46 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 1.07 | 1.09 |
