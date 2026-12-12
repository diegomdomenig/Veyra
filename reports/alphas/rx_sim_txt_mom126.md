# rx_sim_txt_mom126

10-K business-text peers (top 10, similarity-weighted): peer 6-month residual return (text-industry momentum, propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.28 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, best half-life | 1.05 |
| **Sharpe, net of 5 bps/side** | **0.80** |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.76 |
| annual return, net of 5 bps | 1.93% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 1.46% / 1.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.07 | 0.10 | 0.02 | 0.04 | -0.02 | 0.57 | 0.03 | 0.17 | 0.08 | -0.19 | -0.19 | -0.24 | -0.15 | 0.09 | 0.39 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 1.02 | 0.52% | 1.63% | 12.9% |
| 2 | 0.54 | 0.96 | 1.27% | 0.74% | 5.9% |
| 5 | 0.64 | 0.96 | 1.50% | 0.52% | 4.1% |
| 10 | 0.71 | 0.99 | 1.70% | 0.42% | 3.3% |
| 20 | 0.80 | 1.05 | 1.93% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.46 | 0.46 | 0.48 | 0.48 | 0.50 | 0.50 | 0.53 | 0.54 | 0.52 | 0.49 | 0.52 | 0.53 | 0.51 | 0.52 | 0.50 | 0.50 | 0.51 | 0.50 | 0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 0.96 | 0.63 |
| 2013 | 0.34 | 1.70 | 1.38 |
| 2014 | 0.35 | 0.34 | 0.01 |
| 2015 | 1.06 | 1.62 | 1.45 |
| 2016 | 0.00 | -0.15 | -0.40 |
| 2017 | 0.71 | 1.85 | 1.62 |
| 2018 | 0.58 | 1.54 | 1.32 |
| 2019 | 0.19 | 0.41 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.46 | 0.67 |
