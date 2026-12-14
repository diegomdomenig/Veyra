# dx_insider_sell_cluster_ev__w21_z

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=21, z].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.83% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | 0.07 | -0.03 | 0.06 | 0.01 | -0.01 | -0.05 | -0.09 | 0.02 | -0.02 | 0.11 | -0.03 | 0.07 | -0.01 | 0.04 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.69 | -1.42% | 2.13% | 16.9% |
| 2 | -0.88 | 0.28 | -1.19% | 1.31% | 10.4% |
| 5 | -0.82 | 0.15 | -1.06% | 1.00% | 7.9% |
| 10 | -0.60 | 0.22 | -0.73% | 0.76% | 6.0% |
| 20 | -0.27 | 0.42 | -0.31% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.53 | 0.48 | 0.51 | 0.51 | 0.50 | 0.44 | 0.47 | 0.47 | 0.45 | 0.43 | 0.47 | 0.46 | 0.44 | 0.46 | 0.49 | 0.46 | 0.49 | 0.49 | 0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.76 | 1.13 | 0.39 |
| 2013 | 0.78 | 1.53 | 0.73 |
| 2014 | 0.39 | 0.44 | -0.25 |
| 2015 | 1.12 | -0.22 | -0.87 |
| 2016 | -0.35 | 0.81 | 0.10 |
| 2017 | 0.40 | -2.49 | -3.23 |
| 2018 | 0.35 | 1.28 | 0.61 |
| 2019 | 1.00 | 0.86 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.57 | 0.40 |
