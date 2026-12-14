# dx_jev_stale_fade__n1_z

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=1, z].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | -0.20 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | 0.17% / -0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.07 | 0.09 | -0.02 | -0.05 | -0.06 | -0.02 | -0.07 | 0.03 | 0.03 | 0.03 | 0.10 | 0.04 | -0.10 | 0.03 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 0.05 | -2.80% | 2.85% | 22.6% |
| 2 | -0.77 | -0.21 | -1.96% | 1.19% | 9.4% |
| 5 | -0.74 | -0.27 | -1.54% | 0.74% | 5.8% |
| 10 | -0.66 | -0.25 | -1.29% | 0.55% | 4.4% |
| 20 | -0.56 | -0.20 | -1.11% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.27 | 0.31 | -0.54 | -0.99 | 0.36 | 0.35 | 1.13 | 0.34 | 1.49 | 0.15 | -0.46 | -0.01 | -0.01 | 0.88 | 0.59 | -0.87 | 0.46 | -0.88 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | -0.17 | -0.93 |
| 2013 | 1.16 | -2.02 | -2.45 |
| 2014 | 1.12 | 0.43 | -0.22 |
| 2015 | -1.33 | -0.42 | -0.70 |
| 2016 | 0.72 | 0.44 | 0.18 |
| 2017 | 3.78 | -0.35 | -0.64 |
| 2018 | -4.56 | 0.15 | -0.08 |
| 2019 | 5.02 | -0.31 | -0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.92 | 0.32 |
