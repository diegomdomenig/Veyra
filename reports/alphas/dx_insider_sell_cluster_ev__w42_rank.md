# dx_insider_sell_cluster_ev__w42_rank

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=42, rank].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.45 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.74% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.03 | 0.10 | -0.05 | 0.07 | 0.04 | 0.05 | -0.02 | -0.08 | 0.01 | -0.01 | 0.09 | -0.05 | 0.04 | 0.02 | 0.05 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.95 | -0.70% | 1.47% | 11.7% |
| 2 | -0.40 | 0.66 | -0.43% | 0.90% | 7.1% |
| 5 | -0.31 | 0.56 | -0.33% | 0.70% | 5.5% |
| 10 | -0.13 | 0.62 | -0.14% | 0.56% | 4.4% |
| 20 | 0.10 | 0.75 | 0.11% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.23 | 0.24 | 0.19 | 0.16 | 0.17 | 0.16 | 0.13 | 0.17 | 0.13 | 0.20 | 0.18 | 0.18 | 0.17 | 0.20 | 0.18 | 0.24 | 0.22 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 1.38 | 0.65 |
| 2013 | 0.52 | 1.95 | 1.24 |
| 2014 | 0.50 | 1.45 | 0.83 |
| 2015 | 0.52 | -0.80 | -1.42 |
| 2016 | -0.03 | 1.58 | 0.91 |
| 2017 | -0.03 | -2.39 | -3.11 |
| 2018 | 0.45 | 1.37 | 0.75 |
| 2019 | 0.50 | 1.34 | 0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.33 | 0.15 |
