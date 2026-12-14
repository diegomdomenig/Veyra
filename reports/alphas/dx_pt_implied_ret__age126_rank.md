# dx_pt_implied_ret__age126_rank

Target-implied return: mean of each broker's latest price target (at most `age` sessions old, split-adjusted) over the close, minus 1; names without a live target are left out [age=126, rank].

Family D, catalogue idea AN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | 0.12% / 0.05% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.29 | 0.04 | -0.11 | -0.02 | 0.10 | -0.57 | -0.25 | -0.11 | -0.21 | 0.16 | 0.23 | 0.16 | 0.19 | -0.05 | 0.50 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.28 | -1.01% | 1.45% | 11.5% |
| 2 | -0.31 | 0.08 | -0.68% | 0.62% | 4.9% |
| 5 | -0.33 | -0.00 | -0.73% | 0.47% | 3.7% |
| 10 | -0.35 | -0.06 | -0.79% | 0.40% | 3.1% |
| 20 | -0.36 | -0.10 | -0.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.18 | -0.20 | -0.24 | -0.28 | -0.31 | -0.34 | -0.36 | -0.39 | -0.40 | -0.41 | -0.41 | -0.43 | -0.44 | -0.45 | -0.43 | -0.41 | -0.45 | -0.45 | -0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 2.71 | 2.25 |
| 2013 | 0.12 | -0.05 | -0.53 |
| 2014 | 0.00 | -0.75 | -1.19 |
| 2015 | -0.87 | -0.88 | -1.20 |
| 2016 | 0.40 | 0.80 | 0.44 |
| 2017 | -0.16 | -0.73 | -1.18 |
| 2018 | -0.94 | -1.46 | -1.84 |
| 2019 | 0.57 | 0.85 | 0.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.48 | 0.24 |
