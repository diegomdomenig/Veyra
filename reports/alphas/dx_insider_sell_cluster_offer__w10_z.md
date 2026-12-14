# dx_insider_sell_cluster_offer__w10_z

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with an offering or shelf registration in the last 126 sessions (catalogue section 4, interaction 14) [w=10, z].

Family D, catalogue idea IN6x4.14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.83% / -0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.12 | 0.07 | 0.02 | 0.11 | -0.03 | 0.44 | 0.01 | 0.06 | 0.09 | -0.17 | -0.08 | -0.15 | -0.07 | 0.04 | 0.25 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.87 | -1.79% | 2.88% | 22.8% |
| 2 | -0.80 | 0.58 | -1.21% | 1.83% | 14.5% |
| 5 | -0.69 | 0.41 | -1.01% | 1.35% | 10.7% |
| 10 | -0.46 | 0.43 | -0.64% | 0.98% | 7.8% |
| 20 | -0.10 | 0.60 | -0.13% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.57 | 0.59 | 0.55 | 0.59 | 0.58 | 0.55 | 0.49 | 0.50 | 0.55 | 0.56 | 0.61 | 0.56 | 0.60 | 0.70 | 0.75 | 0.69 | 0.81 | 0.86 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.77 | 0.99 | 0.15 |
| 2013 | 1.24 | 1.80 | 0.90 |
| 2014 | 0.65 | 0.84 | 0.02 |
| 2015 | 1.58 | 1.12 | 0.50 |
| 2016 | -0.59 | -0.85 | -1.53 |
| 2017 | 0.65 | -1.22 | -2.00 |
| 2018 | 0.68 | 0.72 | 0.14 |
| 2019 | 0.56 | 1.39 | 0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.91 | 0.55 |
