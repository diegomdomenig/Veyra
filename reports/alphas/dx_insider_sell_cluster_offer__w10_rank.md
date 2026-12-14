# dx_insider_sell_cluster_offer__w10_rank

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with an offering or shelf registration in the last 126 sessions (catalogue section 4, interaction 14) [w=10, rank].

Family D, catalogue idea IN6x4.14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.19** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.89% / 0.58% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | 0.12 | 0.03 | 0.06 | -0.00 | 0.87 | 0.07 | 0.28 | 0.14 | -0.26 | -0.28 | -0.27 | -0.25 | 0.13 | 0.85 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.32 | -1.37% | 2.02% | 16.0% |
| 2 | -0.18 | 0.31 | -0.52% | 1.17% | 9.3% |
| 5 | -0.05 | 0.32 | -0.16% | 0.89% | 7.1% |
| 10 | 0.07 | 0.35 | 0.24% | 0.67% | 5.4% |
| 20 | 0.19 | 0.41 | 0.67% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.54 | 0.53 | 0.56 | 0.58 | 0.53 | 0.53 | 0.51 | 0.53 | 0.54 | 0.53 | 0.56 | 0.57 | 0.57 | 0.62 | 0.64 | 0.54 | 0.60 | 0.64 | 0.63 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | -0.22 | -0.47 |
| 2013 | 0.76 | 1.20 | 0.89 |
| 2014 | 0.51 | 0.83 | 0.54 |
| 2015 | 1.36 | 1.40 | 1.23 |
| 2016 | 0.00 | -1.35 | -1.58 |
| 2017 | 0.61 | 0.61 | 0.38 |
| 2018 | 0.76 | 0.87 | 0.68 |
| 2019 | -0.01 | 0.08 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.82 | 0.29 |
