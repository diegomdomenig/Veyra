# rx_sim_rd_mom12_1

R&D/technology-paragraph text peers (top 10, B9 proxy): peer 12-1 month residual return (propagation).

Family B, catalogue idea B9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.71 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, best half-life | 0.99 |
| **Sharpe, net of 5 bps/side** | **0.73** |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.69 |
| annual return, net of 5 bps | 1.75% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 1.47% / 0.89% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.14 | -0.00 | 0.02 | 0.03 | 0.62 | 0.03 | 0.24 | 0.03 | -0.18 | -0.21 | -0.26 | -0.20 | 0.16 | 0.44 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 1.02 | 1.00% | 1.22% | 9.7% |
| 2 | 0.68 | 1.03 | 1.61% | 0.57% | 4.5% |
| 5 | 0.73 | 1.01 | 1.72% | 0.43% | 3.4% |
| 10 | 0.73 | 0.99 | 1.75% | 0.35% | 2.8% |
| 20 | 0.73 | 0.96 | 1.76% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.55 | 0.55 | 0.54 | 0.55 | 0.55 | 0.53 | 0.53 | 0.51 | 0.52 | 0.51 | 0.50 | 0.51 | 0.50 | 0.50 | 0.50 | 0.53 | 0.50 | 0.52 | 0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 0.29 | -0.09 |
| 2013 | 0.49 | 2.27 | 1.96 |
| 2014 | 0.30 | 1.02 | 0.72 |
| 2015 | 1.61 | 1.63 | 1.47 |
| 2016 | 0.00 | -0.40 | -0.69 |
| 2017 | 0.61 | 1.22 | 0.95 |
| 2018 | 0.90 | 1.69 | 1.44 |
| 2019 | 0.36 | 0.09 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.53 | 0.65 |
