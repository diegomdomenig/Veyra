# rx_stat_peer_mom_out

Correlation peers outside the own SIC2 (top 10 by 252d return corr): corr-weighted mean of the peers' 12-1 momentum (propagate).

Family B, catalogue idea B4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.91 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.76 |
| **Sharpe, net of 5 bps/side** | **0.50** |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 5.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year | 1.59% / 1.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.15 | -0.05 | 0.06 | 0.09 | 0.81 | 0.03 | 0.40 | 0.03 | -0.26 | -0.28 | -0.32 | -0.31 | 0.19 | 0.75 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.77 | 1.21% | 1.35% | 10.7% |
| 2 | 0.50 | 0.76 | 1.82% | 0.70% | 5.6% |
| 5 | 0.48 | 0.69 | 1.76% | 0.53% | 4.2% |
| 10 | 0.40 | 0.59 | 1.51% | 0.43% | 3.4% |
| 20 | 0.32 | 0.48 | 1.21% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.89 | 0.86 | 0.87 | 0.89 | 0.89 | 0.88 | 0.88 | 0.85 | 0.85 | 0.80 | 0.79 | 0.80 | 0.77 | 0.76 | 0.73 | 0.73 | 0.71 | 0.71 | 0.72 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.10 | 0.97 | 0.60 |
| 2013 | 0.66 | 0.77 | 0.35 |
| 2014 | 0.58 | 1.38 | 0.94 |
| 2015 | 2.26 | 1.93 | 1.75 |
| 2016 | -0.58 | -0.83 | -1.08 |
| 2017 | 0.71 | 0.76 | 0.46 |
| 2018 | 1.41 | 1.00 | 0.75 |
| 2019 | 1.21 | 0.41 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 1.08 | 0.91 |
