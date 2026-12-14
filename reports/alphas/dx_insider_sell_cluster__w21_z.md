# dx_insider_sell_cluster__w21_z

Minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions, residualised each session on the rank of the 126-session return [w=21, z].

Family D, catalogue idea IN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.76 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.97% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.06 | -0.01 | 0.10 | -0.01 | 0.25 | 0.01 | -0.02 | 0.07 | -0.09 | -0.02 | -0.10 | -0.03 | 0.03 | 0.12 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.80 | -1.06% | 1.84% | 14.6% |
| 2 | -0.62 | 0.52 | -0.79% | 1.20% | 9.5% |
| 5 | -0.50 | 0.45 | -0.64% | 0.95% | 7.5% |
| 10 | -0.27 | 0.55 | -0.32% | 0.74% | 5.9% |
| 20 | 0.08 | 0.76 | 0.10% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.52 | 0.51 | 0.55 | 0.56 | 0.54 | 0.50 | 0.53 | 0.52 | 0.52 | 0.51 | 0.55 | 0.56 | 0.56 | 0.59 | 0.62 | 0.60 | 0.65 | 0.65 | 0.68 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 1.44 | 0.72 |
| 2013 | 0.71 | 1.78 | 1.02 |
| 2014 | 0.46 | 0.99 | 0.26 |
| 2015 | 1.15 | 0.66 | 0.07 |
| 2016 | -0.46 | -0.03 | -0.72 |
| 2017 | 0.53 | -1.85 | -2.53 |
| 2018 | 0.67 | 1.76 | 1.05 |
| 2019 | 0.58 | 1.39 | 0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.65 | 0.24 |
