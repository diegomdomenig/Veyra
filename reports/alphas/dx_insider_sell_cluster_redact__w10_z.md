# dx_insider_sell_cluster_redact__w10_z

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with a CT ORDER in the last 252 sessions (catalogue section 4, interaction 19) [w=10, z].

Family D, catalogue idea IN6x4.19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.48 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year | 0.92% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.06 | 0.00 | 0.10 | -0.02 | 0.41 | -0.00 | 0.04 | 0.08 | -0.15 | -0.06 | -0.14 | -0.04 | 0.01 | 0.22 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.90 | -1.74% | 2.88% | 22.8% |
| 2 | -0.77 | 0.59 | -1.18% | 1.83% | 14.5% |
| 5 | -0.61 | 0.49 | -0.89% | 1.35% | 10.7% |
| 10 | -0.33 | 0.56 | -0.46% | 0.98% | 7.8% |
| 20 | 0.05 | 0.74 | 0.06% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.56 | 0.58 | 0.54 | 0.58 | 0.57 | 0.54 | 0.48 | 0.49 | 0.54 | 0.57 | 0.64 | 0.58 | 0.60 | 0.69 | 0.74 | 0.70 | 0.81 | 0.85 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | 1.35 | 0.53 |
| 2013 | 1.25 | 1.65 | 0.81 |
| 2014 | 0.73 | 0.86 | 0.07 |
| 2015 | 1.56 | 1.19 | 0.57 |
| 2016 | -0.67 | -0.58 | -1.29 |
| 2017 | 0.69 | -0.99 | -1.78 |
| 2018 | 0.79 | 0.76 | 0.18 |
| 2019 | 0.48 | 1.58 | 0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.88 | 0.57 |
