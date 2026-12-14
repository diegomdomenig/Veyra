# dx_insider_sell_cluster__w10_z

Minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions, residualised each session on the rank of the 126-session return [w=10, z].

Family D, catalogue idea IN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | 0.91% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | 0.07 | 0.00 | 0.11 | -0.02 | 0.41 | 0.00 | 0.05 | 0.08 | -0.16 | -0.07 | -0.15 | -0.05 | 0.03 | 0.23 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.94 | -1.66% | 2.86% | 22.7% |
| 2 | -0.73 | 0.65 | -1.10% | 1.83% | 14.5% |
| 5 | -0.60 | 0.51 | -0.86% | 1.35% | 10.7% |
| 10 | -0.34 | 0.57 | -0.46% | 0.98% | 7.8% |
| 20 | 0.05 | 0.77 | 0.07% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.57 | 0.58 | 0.55 | 0.57 | 0.55 | 0.54 | 0.47 | 0.48 | 0.54 | 0.56 | 0.62 | 0.56 | 0.59 | 0.69 | 0.74 | 0.69 | 0.80 | 0.86 | 0.82 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.71 | 1.33 | 0.48 |
| 2013 | 1.31 | 1.83 | 0.97 |
| 2014 | 0.68 | 0.96 | 0.14 |
| 2015 | 1.56 | 1.12 | 0.49 |
| 2016 | -0.62 | -0.58 | -1.30 |
| 2017 | 0.66 | -1.08 | -1.89 |
| 2018 | 0.77 | 0.82 | 0.23 |
| 2019 | 0.58 | 1.60 | 0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.89 | 0.59 |
