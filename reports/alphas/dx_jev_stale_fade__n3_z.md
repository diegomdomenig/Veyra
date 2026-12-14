# dx_jev_stale_fade__n3_z

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=3, z].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.1697 / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 10.0% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year | 0.71% / 1.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.02 | 0.03 | -0.01 | 0.04 | -0.08 | -0.03 | -0.02 | -0.02 | 0.03 | 0.01 | -0.01 | -0.03 | 0.05 | 0.02 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 0.45 | -13.09% | 16.84% | 133.7% |
| 2 | -0.57 | 0.49 | -3.34% | 6.00% | 47.6% |
| 5 | -0.23 | 0.56 | -0.98% | 3.17% | 25.2% |
| 10 | 0.00 | 0.64 | 0.01% | 1.95% | 15.5% |
| 20 | 0.13 | 0.64 | 0.39% | 1.26% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | 0.45 | -0.47 | -0.07 | 0.07 | -0.14 | -0.23 | -0.29 | -0.26 | 0.32 | 0.05 | -0.27 | -0.34 | 0.37 | -0.21 | -0.28 | -0.03 | -0.02 | 0.07 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | -0.38 | -1.00 |
| 2013 | -0.41 | 1.16 | 0.67 |
| 2014 | 0.01 | 2.28 | 1.69 |
| 2015 | 0.17 | 1.07 | 0.51 |
| 2016 | 1.32 | 0.53 | 0.10 |
| 2017 | -1.12 | 2.54 | 1.97 |
| 2018 | -0.21 | -0.52 | -0.91 |
| 2019 | -0.99 | -0.78 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.07 | -0.01 |
