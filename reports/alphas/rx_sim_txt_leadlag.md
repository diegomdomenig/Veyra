# rx_sim_txt_leadlag

10-K business-text peers (top 5 cosine): vol-scaled peer residual return of the day (propagation, own stock catches up).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.57 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.48 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **-1.07** |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -1.85 |
| annual return, net of 5 bps | -2.25% |
| daily turnover | 27.1% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year | 1.00% / 0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.24 | -0.01 | 0.05 | 0.05 | -0.06 | 0.33 | 0.36 | 0.13 | 0.08 | -0.12 | -0.13 | -0.13 | -0.09 | 0.11 | 0.27 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.23 | 1.48 | -14.67% | 17.42% | 138.2% |
| 2 | -3.71 | 1.25 | -7.50% | 9.78% | 77.6% |
| 5 | -2.52 | 0.86 | -5.10% | 6.60% | 52.4% |
| 10 | -1.80 | 0.67 | -3.66% | 4.78% | 37.9% |
| 20 | -1.07 | 0.67 | -2.25% | 3.41% | 27.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.14 | -0.01 | -0.11 | 0.10 | -0.21 | 0.04 | -0.07 | 0.05 | 0.13 | -0.17 | -0.04 | 0.07 | -0.10 | 0.14 | 0.21 | -0.04 | 0.12 | 0.12 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.74 | 1.25 | -0.83 |
| 2013 | 1.43 | 2.31 | -0.12 |
| 2014 | 0.37 | 1.08 | -0.59 |
| 2015 | -0.08 | 0.81 | -0.69 |
| 2016 | 0.00 | 1.07 | -0.63 |
| 2017 | 0.14 | -0.19 | -1.85 |
| 2018 | 0.31 | 1.02 | -0.55 |
| 2019 | 0.08 | -1.40 | -3.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.16 | 0.27 |
