# rx_comp_spread_ewm2

Named-competitor graph (10-K): competitors' minus own residual return, EWMA with a 2-session half-life (smoothed gap reversion).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0079 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 4.52 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.33 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 14.8% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year | 2.23% / -0.28% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.21 | 0.03 | -0.09 | -0.00 | 0.13 | -0.27 | -0.40 | -0.08 | -0.14 | 0.06 | 0.14 | 0.08 | 0.13 | -0.06 | 0.28 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 1.33 | -5.46% | 8.60% | 68.3% |
| 2 | -0.77 | 0.98 | -1.73% | 3.68% | 29.2% |
| 5 | -0.23 | 0.97 | -0.53% | 2.50% | 19.8% |
| 10 | -0.06 | 0.82 | -0.15% | 1.86% | 14.8% |
| 20 | -0.08 | 0.56 | -0.21% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.79 | -0.06 | -0.06 | 0.03 | 0.02 | 0.07 | 0.11 | 0.23 | 0.20 | 0.04 | 0.03 | 0.07 | -0.00 | -0.12 | 0.00 | 0.18 | 0.11 | 0.15 | 0.13 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.95 | 2.10 | 1.20 |
| 2013 | 1.02 | 1.82 | 0.76 |
| 2014 | 1.13 | 0.35 | -0.53 |
| 2015 | 0.55 | -1.70 | -2.50 |
| 2016 | 0.90 | 3.11 | 2.26 |
| 2017 | 1.25 | 1.39 | 0.34 |
| 2018 | 0.41 | -1.33 | -2.11 |
| 2019 | 0.09 | 1.19 | 0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.87 | 0.96 |
