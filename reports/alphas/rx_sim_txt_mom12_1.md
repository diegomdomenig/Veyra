# rx_sim_txt_mom12_1

10-K business-text peers (top 10): peer 12-1 month residual return (propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, best half-life | 0.97 |
| **Sharpe, net of 5 bps/side** | **0.74** |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.70 |
| annual return, net of 5 bps | 1.90% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 1.54% / 0.95% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.08 | 0.15 | -0.02 | 0.02 | 0.04 | 0.67 | 0.00 | 0.25 | 0.04 | -0.21 | -0.22 | -0.26 | -0.22 | 0.15 | 0.50 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 1.09 | 1.32% | 1.21% | 9.6% |
| 2 | 0.70 | 1.02 | 1.80% | 0.57% | 4.6% |
| 5 | 0.73 | 1.00 | 1.88% | 0.42% | 3.3% |
| 10 | 0.74 | 0.97 | 1.90% | 0.35% | 2.8% |
| 20 | 0.73 | 0.94 | 1.88% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.62 | 0.60 | 0.59 | 0.59 | 0.59 | 0.57 | 0.56 | 0.56 | 0.58 | 0.57 | 0.56 | 0.57 | 0.55 | 0.53 | 0.53 | 0.54 | 0.53 | 0.52 | 0.52 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 0.27 | -0.07 |
| 2013 | 0.22 | 1.58 | 1.29 |
| 2014 | 0.45 | 0.91 | 0.61 |
| 2015 | 1.62 | 1.60 | 1.44 |
| 2016 | 0.26 | -0.13 | -0.40 |
| 2017 | 0.82 | 1.07 | 0.83 |
| 2018 | 1.10 | 1.97 | 1.75 |
| 2019 | 0.44 | 0.17 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.67 | 0.84 |
