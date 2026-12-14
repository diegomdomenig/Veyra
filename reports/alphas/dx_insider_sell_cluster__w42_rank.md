# dx_insider_sell_cluster__w42_rank

Minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions, residualised each session on the rank of the 126-session return [w=42, rank].

Family D, catalogue idea IN6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.82% / 0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.21 | 0.11 | 0.02 | 0.08 | -0.01 | 0.76 | 0.08 | 0.18 | 0.14 | -0.23 | -0.22 | -0.25 | -0.21 | 0.12 | 0.67 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.59 | -0.51% | 1.27% | 10.1% |
| 2 | -0.01 | 0.56 | -0.02% | 0.76% | 6.0% |
| 5 | 0.09 | 0.56 | 0.16% | 0.61% | 4.8% |
| 10 | 0.19 | 0.60 | 0.36% | 0.51% | 4.1% |
| 20 | 0.30 | 0.64 | 0.59% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.22 | 0.21 | 0.23 | 0.23 | 0.21 | 0.19 | 0.19 | 0.20 | 0.21 | 0.22 | 0.25 | 0.23 | 0.23 | 0.22 | 0.22 | 0.20 | 0.22 | 0.24 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | 0.40 | -0.02 |
| 2013 | 0.37 | 1.77 | 1.37 |
| 2014 | 0.33 | 1.43 | 0.99 |
| 2015 | 0.62 | 0.99 | 0.72 |
| 2016 | -0.05 | -0.93 | -1.26 |
| 2017 | 0.00 | -0.25 | -0.60 |
| 2018 | 0.44 | 1.57 | 1.25 |
| 2019 | -0.03 | 0.48 | 0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.40 | -0.07 |
