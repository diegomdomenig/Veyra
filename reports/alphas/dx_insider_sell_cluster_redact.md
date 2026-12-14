# dx_insider_sell_cluster_redact

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with a CT ORDER in the last 252 sessions (catalogue section 4, interaction 19) [w=21, rank].

Family D, catalogue idea IN6x4.19; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **0.24** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 0.90% / 0.61% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | 0.11 | 0.03 | 0.07 | -0.01 | 0.85 | 0.07 | 0.25 | 0.14 | -0.25 | -0.26 | -0.26 | -0.24 | 0.13 | 0.81 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.43 | -0.93% | 1.68% | 13.3% |
| 2 | -0.08 | 0.44 | -0.20% | 1.00% | 8.0% |
| 5 | 0.03 | 0.45 | 0.09% | 0.80% | 6.3% |
| 10 | 0.14 | 0.47 | 0.37% | 0.65% | 5.2% |
| 20 | 0.24 | 0.51 | 0.71% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.37 | 0.38 | 0.39 | 0.38 | 0.42 | 0.39 | 0.39 | 0.42 | 0.42 | 0.41 | 0.47 | 0.44 | 0.41 | 0.43 | 0.42 | 0.42 | 0.51 | 0.56 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | -0.00 | -0.32 |
| 2013 | 0.21 | 1.33 | 0.99 |
| 2014 | 0.28 | 1.11 | 0.75 |
| 2015 | 1.13 | 1.34 | 1.14 |
| 2016 | -0.13 | -1.37 | -1.63 |
| 2017 | 0.37 | 0.37 | 0.09 |
| 2018 | 0.69 | 1.09 | 0.85 |
| 2019 | 0.05 | 0.34 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.56 | 0.04 |
