# dx_pt_implied_ret__age252_z

Target-implied return: mean of each broker's latest price target (at most `age` sessions old, split-adjusted) over the close, minus 1; names without a live target are left out [age=252, z].

Family D, catalogue idea AN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.70 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | -0.45% / -0.13% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.29 | 0.08 | -0.12 | -0.09 | 0.08 | -0.74 | -0.22 | -0.18 | -0.17 | 0.18 | 0.29 | 0.16 | 0.25 | -0.08 | 0.70 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.07 | -1.66% | 1.15% | 9.1% |
| 2 | -0.40 | -0.17 | -1.40% | 0.57% | 4.5% |
| 5 | -0.44 | -0.24 | -1.52% | 0.45% | 3.6% |
| 10 | -0.48 | -0.30 | -1.68% | 0.39% | 3.1% |
| 20 | -0.52 | -0.35 | -1.80% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.38 | -0.41 | -0.43 | -0.45 | -0.45 | -0.47 | -0.49 | -0.53 | -0.53 | -0.54 | -0.54 | -0.56 | -0.56 | -0.57 | -0.55 | -0.54 | -0.56 | -0.56 | -0.56 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.12 | 1.28 | 0.98 |
| 2013 | -0.20 | -0.49 | -0.74 |
| 2014 | -0.40 | -1.36 | -1.60 |
| 2015 | -1.15 | -0.90 | -1.08 |
| 2016 | 0.53 | 1.16 | 0.93 |
| 2017 | -0.33 | -0.59 | -0.85 |
| 2018 | -1.04 | -0.77 | -1.02 |
| 2019 | 0.10 | 0.40 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.60 | 0.04 |
