# dx_jev_stale_fade__n3_rank

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=3, rank].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 11.8% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year | 0.25% / 1.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.01 | 0.03 | -0.01 | 0.05 | -0.07 | -0.04 | -0.02 | -0.01 | 0.03 | 0.01 | -0.01 | -0.03 | 0.04 | 0.02 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.44 | -13.28% | 16.84% | 133.6% |
| 2 | -0.60 | 0.56 | -3.77% | 7.03% | 55.8% |
| 5 | -0.28 | 0.60 | -1.29% | 3.84% | 30.5% |
| 10 | -0.11 | 0.60 | -0.39% | 2.36% | 18.8% |
| 20 | -0.01 | 0.56 | -0.04% | 1.49% | 11.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | 0.48 | -0.52 | -0.10 | 0.11 | -0.15 | -0.24 | -0.22 | -0.27 | 0.25 | 0.06 | -0.29 | -0.34 | 0.31 | -0.12 | -0.28 | -0.02 | 0.05 | 0.01 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | -0.59 | -1.29 |
| 2013 | -0.30 | 0.89 | 0.33 |
| 2014 | -0.20 | 1.85 | 1.19 |
| 2015 | 0.11 | 0.95 | 0.34 |
| 2016 | 1.35 | 0.84 | 0.34 |
| 2017 | -1.10 | 2.82 | 2.15 |
| 2018 | -0.12 | -0.50 | -0.95 |
| 2019 | -0.81 | -1.01 | -1.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.11 | -0.08 |
