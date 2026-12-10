# trade_size

Change in dollars per trade, 5-session over 252-session (falling = retail inflow).

Family G, catalogue idea G11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 0.60% / 0.53% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.11 | 0.03 | 0.03 | 0.91 | 0.07 | 0.36 | 0.19 | -0.31 | 0.91 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.14 | -3.02% | 3.18% | 25.3% |
| 2 | -0.49 | 0.10 | -1.58% | 1.64% | 13.0% |
| 5 | -0.21 | 0.17 | -0.70% | 1.01% | 8.0% |
| 10 | -0.03 | 0.23 | -0.11% | 0.69% | 5.5% |
| 20 | 0.09 | 0.29 | 0.32% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.33 | 0.38 | 0.41 | 0.43 | 0.48 | 0.54 | 0.58 | 0.58 | 0.61 | 0.64 | 0.66 | 0.66 | 0.67 | 0.65 | 0.64 | 0.62 | 0.66 | 0.70 | 0.70 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | -0.29 | -0.50 |
| 2013 | 0.99 | 1.11 | 0.86 |
| 2014 | 0.46 | 1.17 | 0.89 |
| 2015 | 1.78 | 1.36 | 1.20 |
| 2016 | -1.06 | -1.38 | -1.58 |
| 2017 | 0.34 | 0.51 | 0.27 |
| 2018 | 0.73 | 0.66 | 0.47 |
| 2019 | -0.02 | -0.39 | -0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.69 | 0.39 |
