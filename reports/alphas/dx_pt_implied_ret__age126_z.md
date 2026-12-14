# dx_pt_implied_ret__age126_z

Target-implied return: mean of each broker's latest price target (at most `age` sessions old, split-adjusted) over the close, minus 1; names without a live target are left out [age=126, z].

Family D, catalogue idea AN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year | -0.58% / 0.28% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.13 | -0.14 | -0.07 | 0.09 | -0.55 | -0.27 | -0.12 | -0.19 | 0.14 | 0.24 | 0.14 | 0.21 | -0.06 | 0.49 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.10 | -1.37% | 1.46% | 11.6% |
| 2 | -0.40 | -0.10 | -1.18% | 0.64% | 5.1% |
| 5 | -0.44 | -0.19 | -1.28% | 0.49% | 3.9% |
| 10 | -0.48 | -0.25 | -1.40% | 0.42% | 3.3% |
| 20 | -0.50 | -0.29 | -1.46% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.16 | -0.18 | -0.22 | -0.26 | -0.27 | -0.30 | -0.33 | -0.35 | -0.36 | -0.37 | -0.38 | -0.39 | -0.39 | -0.40 | -0.38 | -0.37 | -0.41 | -0.39 | -0.41 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 1.95 | 1.57 |
| 2013 | 0.05 | -0.48 | -0.80 |
| 2014 | 0.08 | -0.76 | -1.07 |
| 2015 | -0.82 | -0.88 | -1.12 |
| 2016 | 0.20 | 0.88 | 0.60 |
| 2017 | -0.13 | -1.01 | -1.38 |
| 2018 | -0.74 | -1.14 | -1.48 |
| 2019 | 0.46 | 0.57 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.42 | 0.25 |
