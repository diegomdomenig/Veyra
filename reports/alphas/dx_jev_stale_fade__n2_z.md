# dx_jev_stale_fade__n2_z

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=2, z].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0209 |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 0.1% |
| cost-model cost a year | 0.05% |
| long leg / short leg excess return a year | -0.01% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.00 | -0.02 | 0.02 | -0.00 | -0.00 | 0.00 | -0.00 | 0.01 | 0.01 | 0.00 | -0.00 | 0.00 | 0.03 | 0.00 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.35 | 0.00% | 0.01% | 0.1% |
| 2 | -0.14 | -0.01 | -0.53% | 0.29% | 2.3% |
| 5 | -0.14 | -0.01 | -0.53% | 0.29% | 2.3% |
| 10 | -0.14 | -0.01 | -0.53% | 0.29% | 2.3% |
| 20 | -0.14 | -0.01 | -0.53% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -2.09 | -2.70 | 15.13 | -2.77 | 7.71 | -3.00 | -1.87 | 6.41 | -2.35 | 10.23 | 8.47 | 7.08 | -6.38 | 16.94 | -7.14 | -4.92 | 11.96 | -1.64 | -17.73 | 15.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -2.09 | 1.00 | 0.07 |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | nan | n/a | n/a |
| 2019 | nan | n/a | n/a |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -6.36 | 0.14 | 0.40 |
