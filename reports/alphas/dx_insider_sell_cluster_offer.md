# dx_insider_sell_cluster_offer

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with an offering or shelf registration in the last 126 sessions (catalogue section 4, interaction 14) [w=21, rank].

Family D, catalogue idea IN6x4.14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.93% / 0.59% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.20 | 0.11 | 0.03 | 0.07 | -0.01 | 0.85 | 0.07 | 0.25 | 0.14 | -0.26 | -0.26 | -0.26 | -0.24 | 0.13 | 0.81 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.39 | -0.97% | 1.63% | 12.9% |
| 2 | -0.11 | 0.40 | -0.26% | 0.97% | 7.7% |
| 5 | 0.02 | 0.43 | 0.06% | 0.78% | 6.2% |
| 10 | 0.14 | 0.46 | 0.37% | 0.65% | 5.1% |
| 20 | 0.25 | 0.51 | 0.72% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.38 | 0.36 | 0.40 | 0.42 | 0.41 | 0.39 | 0.43 | 0.42 | 0.41 | 0.40 | 0.43 | 0.43 | 0.43 | 0.45 | 0.44 | 0.41 | 0.46 | 0.51 | 0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | -0.02 | -0.33 |
| 2013 | 0.22 | 1.34 | 1.00 |
| 2014 | 0.26 | 1.14 | 0.78 |
| 2015 | 1.13 | 1.34 | 1.14 |
| 2016 | -0.11 | -1.32 | -1.57 |
| 2017 | 0.38 | 0.37 | 0.09 |
| 2018 | 0.70 | 1.08 | 0.85 |
| 2019 | 0.06 | 0.33 | 0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.56 | 0.04 |
