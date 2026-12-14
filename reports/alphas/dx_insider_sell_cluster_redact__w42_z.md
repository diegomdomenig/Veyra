# dx_insider_sell_cluster_redact__w42_z

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with a CT ORDER in the last 252 sessions (catalogue section 4, interaction 19) [w=42, z].

Family D, catalogue idea IN6x4.19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.90 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.84% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | 0.02 | -0.00 | 0.08 | -0.04 | 0.12 | 0.01 | -0.10 | 0.06 | -0.02 | 0.04 | -0.03 | 0.05 | -0.00 | 0.06 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.70 | -0.59% | 1.18% | 9.3% |
| 2 | -0.28 | 0.55 | -0.35% | 0.77% | 6.1% |
| 5 | -0.16 | 0.55 | -0.19% | 0.62% | 4.9% |
| 10 | 0.05 | 0.67 | 0.06% | 0.51% | 4.0% |
| 20 | 0.25 | 0.79 | 0.30% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.36 | 0.34 | 0.33 | 0.33 | 0.31 | 0.28 | 0.28 | 0.28 | 0.32 | 0.32 | 0.36 | 0.34 | 0.35 | 0.33 | 0.35 | 0.32 | 0.34 | 0.35 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.61 | 1.04 |
| 2013 | 0.68 | 1.47 | 0.88 |
| 2014 | 0.55 | 0.99 | 0.46 |
| 2015 | 0.77 | 0.12 | -0.39 |
| 2016 | -0.17 | 0.48 | -0.07 |
| 2017 | 0.07 | -1.95 | -2.51 |
| 2018 | 0.55 | 2.13 | 1.60 |
| 2019 | 0.20 | 1.44 | 0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.50 | 0.11 |
