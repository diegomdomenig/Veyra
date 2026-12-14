# dx_pt_implied_ret__age504_z

Target-implied return: mean of each broker's latest price target (at most `age` sessions old, split-adjusted) over the close, minus 1; names without a live target are left out [age=504, z].

Family D, catalogue idea AN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.97 |
| IC t-stat (Newey-West, 10 lags) | -2.66 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year | -0.51% / -0.28% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.28 | 0.05 | -0.10 | -0.10 | 0.04 | -0.82 | -0.18 | -0.29 | -0.15 | 0.22 | 0.33 | 0.16 | 0.28 | -0.12 | 0.80 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.14 | -1.71% | 0.91% | 7.2% |
| 2 | -0.40 | -0.21 | -1.52% | 0.49% | 3.9% |
| 5 | -0.44 | -0.26 | -1.64% | 0.40% | 3.2% |
| 10 | -0.48 | -0.32 | -1.78% | 0.35% | 2.8% |
| 20 | -0.51 | -0.36 | -1.87% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.56 | -0.57 | -0.58 | -0.60 | -0.60 | -0.61 | -0.62 | -0.63 | -0.64 | -0.65 | -0.65 | -0.68 | -0.68 | -0.69 | -0.68 | -0.68 | -0.69 | -0.69 | -0.69 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.05 | 1.05 | 0.78 |
| 2013 | -0.46 | -0.68 | -0.90 |
| 2014 | -0.74 | -1.87 | -2.10 |
| 2015 | -1.39 | -1.04 | -1.18 |
| 2016 | 0.48 | 1.51 | 1.31 |
| 2017 | -0.79 | -0.49 | -0.70 |
| 2018 | -1.08 | -0.59 | -0.81 |
| 2019 | 0.04 | 0.25 | 0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.75 | -0.33 |
