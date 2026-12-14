# dx_jev_stale_fade__n2_z

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=2, z].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0119 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 10.8% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year | 0.25% / 1.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.02 | 0.03 | -0.02 | 0.01 | -0.07 | -0.04 | -0.02 | -0.02 | 0.05 | 0.05 | -0.01 | 0.03 | 0.02 | 0.02 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.19 | -16.90% | 18.38% | 145.9% |
| 2 | -0.95 | 0.25 | -5.42% | 6.59% | 52.3% |
| 5 | -0.48 | 0.42 | -1.99% | 3.47% | 27.5% |
| 10 | -0.21 | 0.50 | -0.71% | 2.13% | 16.9% |
| 20 | -0.08 | 0.48 | -0.23% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.43 | -0.29 | -0.11 | 0.16 | -0.18 | -0.38 | -0.02 | -0.20 | 0.06 | -0.10 | -0.03 | -0.15 | 0.29 | -0.51 | -0.31 | -0.11 | 0.05 | 0.00 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | -1.33 | -2.02 |
| 2013 | -0.03 | 1.92 | 1.36 |
| 2014 | 0.40 | 1.86 | 1.22 |
| 2015 | -0.27 | -0.48 | -1.09 |
| 2016 | 1.26 | 1.68 | 1.22 |
| 2017 | -0.92 | 1.12 | 0.59 |
| 2018 | 0.24 | -1.04 | -1.53 |
| 2019 | -1.26 | 0.11 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.06 | -0.04 |
