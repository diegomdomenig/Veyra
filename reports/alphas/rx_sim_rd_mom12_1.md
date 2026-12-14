# rx_sim_rd_mom12_1

R&D/technology-paragraph text peers (top 10, B9 proxy): peer 12-1 month residual return (propagation).

Family B, catalogue idea B9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.68 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, best half-life | 0.98 |
| **Sharpe, net of 5 bps/side** | **0.73** |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | 0.69 |
| annual return, net of 5 bps | 1.74% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 1.46% / 0.88% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.14 | -0.00 | 0.02 | 0.03 | 0.63 | 0.03 | 0.24 | 0.03 | -0.18 | -0.20 | -0.26 | -0.20 | 0.16 | 0.44 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 1.01 | 0.98% | 1.22% | 9.7% |
| 2 | 0.68 | 1.03 | 1.60% | 0.57% | 4.5% |
| 5 | 0.72 | 1.01 | 1.71% | 0.42% | 3.4% |
| 10 | 0.73 | 0.98 | 1.74% | 0.35% | 2.8% |
| 20 | 0.72 | 0.95 | 1.74% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.54 | 0.55 | 0.54 | 0.54 | 0.55 | 0.52 | 0.52 | 0.51 | 0.51 | 0.51 | 0.49 | 0.50 | 0.50 | 0.50 | 0.50 | 0.52 | 0.50 | 0.52 | 0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 0.29 | -0.09 |
| 2013 | 0.49 | 2.27 | 1.96 |
| 2014 | 0.30 | 1.02 | 0.72 |
| 2015 | 1.61 | 1.63 | 1.47 |
| 2016 | 0.01 | -0.36 | -0.65 |
| 2017 | 0.55 | 1.15 | 0.88 |
| 2018 | 0.91 | 1.69 | 1.44 |
| 2019 | 0.37 | 0.08 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.52 | 0.64 |
