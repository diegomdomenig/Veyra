# frog

12-1 momentum, favouring paths of many small moves (frog in the pan).

Family C, catalogue idea C8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0095 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 1.06% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.07 | 0.17 | -0.00 | 0.01 | 0.03 | 0.87 | -0.00 | 0.27 | 0.09 | -0.24 | -0.22 | -0.27 | -0.21 | 0.15 | 0.82 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.60 | -0.11% | 1.60% | 12.7% |
| 2 | 0.21 | 0.54 | 0.62% | 0.72% | 5.7% |
| 5 | 0.23 | 0.49 | 0.69% | 0.50% | 4.0% |
| 10 | 0.22 | 0.44 | 0.67% | 0.40% | 3.1% |
| 20 | 0.19 | 0.38 | 0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.95 | 0.94 | 0.88 | 0.87 | 0.85 | 0.84 | 0.82 | 0.83 | 0.81 | 0.77 | 0.75 | 0.79 | 0.81 | 0.76 | 0.78 | 0.77 | 0.78 | 0.78 | 0.77 | 0.75 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.80 | 0.60 | 0.24 |
| 2013 | 0.76 | 0.69 | 0.35 |
| 2014 | 1.01 | 0.75 | 0.44 |
| 2015 | 1.71 | 1.09 | 0.85 |
| 2016 | -0.16 | -0.34 | -0.66 |
| 2017 | 1.45 | 1.24 | 0.99 |
| 2018 | 1.44 | 0.61 | 0.41 |
| 2019 | 0.56 | -0.27 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 1.07 | 1.04 |
