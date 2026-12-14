# dx_insider_sell_cluster__w10_rank

Minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions, residualised each session on the rank of the 126-session return [w=10, rank].

Family D, catalogue idea IN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **0.20** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 0.89% / 0.60% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | 0.12 | 0.03 | 0.06 | -0.00 | 0.87 | 0.07 | 0.28 | 0.14 | -0.26 | -0.28 | -0.27 | -0.25 | 0.13 | 0.85 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.30 | -1.38% | 1.97% | 15.7% |
| 2 | -0.20 | 0.28 | -0.58% | 1.16% | 9.2% |
| 5 | -0.04 | 0.32 | -0.14% | 0.87% | 6.9% |
| 10 | 0.08 | 0.36 | 0.28% | 0.67% | 5.3% |
| 20 | 0.20 | 0.42 | 0.70% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.51 | 0.53 | 0.52 | 0.56 | 0.52 | 0.51 | 0.54 | 0.57 | 0.55 | 0.55 | 0.56 | 0.61 | 0.60 | 0.65 | 0.61 | 0.55 | 0.57 | 0.64 | 0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | -0.21 | -0.47 |
| 2013 | 0.69 | 1.20 | 0.90 |
| 2014 | 0.51 | 0.84 | 0.54 |
| 2015 | 1.36 | 1.40 | 1.23 |
| 2016 | -0.09 | -1.30 | -1.52 |
| 2017 | 0.61 | 0.61 | 0.39 |
| 2018 | 0.76 | 0.88 | 0.68 |
| 2019 | -0.02 | 0.08 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.78 | 0.27 |
