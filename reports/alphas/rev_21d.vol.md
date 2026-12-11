# rev_21d.vol

Minus the 21-session return (classic 1-month reversal).

Family A, catalogue idea A; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 10.2% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year | 0.95% / 0.75% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.29 | 0.02 | -0.13 | -0.04 | 0.15 | -0.40 | -0.33 | -0.15 | -0.15 | 0.13 | 0.21 | 0.16 | 0.17 | -0.07 | 0.37 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.98 | -1.70% | 3.68% | 29.2% |
| 2 | 0.06 | 0.93 | 0.14% | 1.74% | 13.8% |
| 5 | 0.07 | 0.71 | 0.17% | 1.28% | 10.2% |
| 10 | -0.05 | 0.45 | -0.14% | 1.02% | 8.1% |
| 20 | -0.18 | 0.20 | -0.51% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.22 | 0.17 | 0.16 | 0.16 | 0.14 | 0.12 | 0.06 | 0.06 | 0.00 | -0.05 | -0.06 | -0.13 | -0.17 | -0.15 | -0.20 | -0.18 | -0.24 | -0.30 | -0.34 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | 2.11 | 1.38 |
| 2013 | 0.43 | 0.99 | 0.15 |
| 2014 | 0.18 | -1.00 | -1.61 |
| 2015 | -0.45 | -0.98 | -1.54 |
| 2016 | 1.36 | 2.01 | 1.39 |
| 2017 | 0.46 | 0.74 | -0.04 |
| 2018 | -0.16 | -0.06 | -0.70 |
| 2019 | 1.12 | 2.09 | 1.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.23 | 0.58 |
