# dx_insider_sell_cluster_offer__w42_z

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with an offering or shelf registration in the last 126 sessions (catalogue section 4, interaction 14) [w=42, z].

Family D, catalogue idea IN6x4.14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.81% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.12 | 0.04 | 0.02 | 0.10 | -0.04 | 0.20 | 0.02 | -0.04 | 0.06 | -0.06 | -0.00 | -0.07 | -0.00 | 0.06 | 0.09 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.51 | -0.83% | 1.17% | 9.3% |
| 2 | -0.49 | 0.37 | -0.58% | 0.76% | 6.0% |
| 5 | -0.34 | 0.39 | -0.41% | 0.61% | 4.9% |
| 10 | -0.12 | 0.52 | -0.14% | 0.50% | 4.0% |
| 20 | 0.13 | 0.70 | 0.15% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.39 | 0.37 | 0.37 | 0.36 | 0.35 | 0.31 | 0.31 | 0.30 | 0.34 | 0.34 | 0.37 | 0.36 | 0.36 | 0.35 | 0.37 | 0.35 | 0.37 | 0.38 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 1.20 | 0.61 |
| 2013 | 0.74 | 1.97 | 1.32 |
| 2014 | 0.62 | 1.29 | 0.71 |
| 2015 | 0.74 | 0.08 | -0.43 |
| 2016 | 0.00 | 0.28 | -0.31 |
| 2017 | 0.07 | -2.05 | -2.61 |
| 2018 | 0.46 | 1.81 | 1.25 |
| 2019 | 0.18 | 1.13 | 0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.54 | 0.11 |
