# ix_rev_last30

Minus the last-half-hour return: log(official close / last trade before 15:30).

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 2.77 |
| IC t-stat (Newey-West, 10 lags) | 6.68 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.86 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **-0.86** |
| Sharpe, net, traded one session later | -1.17 |
| Sharpe, net of the cost model ($100M) | -1.70 |
| annual return, net of 5 bps | -1.64% |
| daily turnover | 22.3% |
| cost-model cost a year | 4.42% |
| long leg / short leg excess return a year | 0.82% / 0.61% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.14 | 0.03 | 0.01 | -0.04 | -0.38 | -0.08 | -0.16 | -0.04 | 0.12 | 0.17 | 0.21 | 0.19 | -0.14 | 0.21 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.38 | 1.86 | -13.79% | 16.60% | 131.8% |
| 2 | -3.61 | 1.89 | -6.17% | 9.15% | 72.6% |
| 5 | -1.98 | 1.51 | -3.48% | 5.89% | 46.8% |
| 10 | -1.27 | 1.11 | -2.32% | 4.09% | 32.4% |
| 20 | -0.86 | 0.74 | -1.64% | 2.81% | 22.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.21 | 0.16 | 0.24 | -0.02 | 0.04 | 0.15 | -0.11 | 0.13 | 0.02 | 0.07 | 0.16 | 0.10 | 0.11 | -0.02 | 0.06 | 0.07 | 0.08 | 0.20 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.40 | 2.73 | 0.79 |
| 2013 | 1.71 | 1.19 | -0.73 |
| 2014 | 0.71 | 1.40 | -0.34 |
| 2015 | 0.20 | -0.05 | -1.39 |
| 2016 | 0.28 | 0.26 | -1.35 |
| 2017 | 0.37 | 0.38 | -1.04 |
| 2018 | 0.99 | -0.72 | -2.31 |
| 2019 | 1.08 | 1.43 | -0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.67 | 1.29 |
