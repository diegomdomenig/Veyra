# dx_jev_stale_fade__n1_z

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=1, z].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 12.5% |
| cost-model cost a year | 2.90% |
| long leg / short leg excess return a year | 0.75% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.01 | 0.02 | -0.04 | 0.04 | -0.13 | -0.09 | -0.07 | -0.03 | 0.09 | 0.07 | 0.00 | 0.06 | 0.01 | 0.04 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.37 | 0.06 | -21.71% | 21.82% | 173.1% |
| 2 | -1.79 | 0.38 | -6.72% | 7.87% | 62.5% |
| 5 | -0.97 | 0.59 | -2.69% | 4.07% | 32.3% |
| 10 | -0.53 | 0.64 | -1.23% | 2.47% | 19.6% |
| 20 | -0.32 | 0.55 | -0.67% | 1.57% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | 0.25 | 0.08 | -0.44 | -0.33 | 0.25 | -0.37 | -0.30 | -0.10 | 0.20 | 0.03 | 0.20 | -0.04 | 0.06 | -0.01 | 0.22 | -0.11 | 0.07 | 0.08 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | 0.16 | -0.84 |
| 2013 | 0.59 | 1.19 | 0.29 |
| 2014 | 0.71 | 1.30 | 0.18 |
| 2015 | -0.48 | -0.11 | -1.05 |
| 2016 | 0.22 | 1.34 | 0.59 |
| 2017 | -0.22 | 2.30 | 1.45 |
| 2018 | -0.78 | -2.28 | -3.15 |
| 2019 | -0.72 | 0.54 | -0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.14 | -0.18 |
