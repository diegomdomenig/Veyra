# frog

12-1 momentum, favouring paths of many small moves (frog in the pan).

Family C, catalogue idea C8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0094 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.51 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 1.03% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.07 | 0.18 | 0.01 | -0.00 | 0.00 | 0.87 | -0.00 | 0.28 | 0.09 | -0.25 | -0.20 | -0.26 | -0.21 | 0.15 | 0.82 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.60 | -0.13% | 1.60% | 12.7% |
| 2 | 0.20 | 0.54 | 0.60% | 0.72% | 5.7% |
| 5 | 0.22 | 0.48 | 0.66% | 0.50% | 4.0% |
| 10 | 0.21 | 0.43 | 0.64% | 0.40% | 3.1% |
| 20 | 0.18 | 0.37 | 0.55% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.94 | 0.93 | 0.87 | 0.86 | 0.84 | 0.84 | 0.81 | 0.83 | 0.80 | 0.77 | 0.75 | 0.78 | 0.80 | 0.75 | 0.77 | 0.77 | 0.78 | 0.77 | 0.77 | 0.74 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.80 | 0.60 | 0.24 |
| 2013 | 0.76 | 0.70 | 0.36 |
| 2014 | 1.01 | 0.75 | 0.44 |
| 2015 | 1.71 | 1.10 | 0.85 |
| 2016 | -0.17 | -0.39 | -0.71 |
| 2017 | 1.43 | 1.21 | 0.96 |
| 2018 | 1.43 | 0.59 | 0.39 |
| 2019 | 0.55 | -0.27 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 1.06 | 1.03 |
