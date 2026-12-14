# dx_insider_sell_cluster_redact__w21_z

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with a CT ORDER in the last 252 sessions (catalogue section 4, interaction 19) [w=21, z].

Family D, catalogue idea IN6x4.19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.99% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | 0.03 | -0.00 | 0.09 | -0.03 | 0.23 | 0.01 | -0.04 | 0.08 | -0.07 | 0.00 | -0.08 | -0.01 | 0.00 | 0.10 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.70 | -1.17% | 1.85% | 14.6% |
| 2 | -0.67 | 0.43 | -0.89% | 1.20% | 9.5% |
| 5 | -0.54 | 0.38 | -0.70% | 0.95% | 7.5% |
| 10 | -0.29 | 0.49 | -0.37% | 0.74% | 5.9% |
| 20 | 0.03 | 0.68 | 0.03% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.53 | 0.51 | 0.55 | 0.57 | 0.54 | 0.50 | 0.52 | 0.52 | 0.52 | 0.51 | 0.54 | 0.56 | 0.54 | 0.57 | 0.60 | 0.58 | 0.63 | 0.63 | 0.66 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 1.30 | 0.63 |
| 2013 | 0.71 | 1.37 | 0.64 |
| 2014 | 0.53 | 0.86 | 0.16 |
| 2015 | 1.21 | 0.65 | 0.07 |
| 2016 | -0.53 | -0.06 | -0.70 |
| 2017 | 0.59 | -1.78 | -2.45 |
| 2018 | 0.68 | 1.61 | 0.93 |
| 2019 | 0.52 | 1.47 | 0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.65 | 0.25 |
