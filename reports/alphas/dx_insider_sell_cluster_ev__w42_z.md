# dx_insider_sell_cluster_ev__w42_z

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=42, z].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.63 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **0.14** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.83% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.09 | -0.02 | 0.06 | 0.00 | 0.02 | -0.03 | -0.10 | 0.01 | -0.02 | 0.09 | -0.02 | 0.07 | 0.01 | 0.04 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.59 | -0.93% | 1.38% | 11.0% |
| 2 | -0.54 | 0.36 | -0.65% | 0.84% | 6.6% |
| 5 | -0.38 | 0.37 | -0.46% | 0.65% | 5.2% |
| 10 | -0.14 | 0.52 | -0.16% | 0.53% | 4.2% |
| 20 | 0.14 | 0.71 | 0.16% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.35 | 0.30 | 0.30 | 0.27 | 0.25 | 0.22 | 0.21 | 0.20 | 0.24 | 0.26 | 0.29 | 0.28 | 0.29 | 0.30 | 0.33 | 0.30 | 0.33 | 0.31 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 1.11 | 0.49 |
| 2013 | 0.62 | 1.49 | 0.84 |
| 2014 | 0.60 | 1.16 | 0.60 |
| 2015 | 0.65 | -0.36 | -0.92 |
| 2016 | -0.20 | 1.46 | 0.85 |
| 2017 | 0.00 | -2.17 | -2.77 |
| 2018 | 0.37 | 1.70 | 1.15 |
| 2019 | 0.68 | 1.20 | 0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.36 | 0.23 |
