# rx_own_holder_distress21

13F holders (active filers): minus the ownership-weighted share of a stock's holders whose 21-session portfolio return is in the bottom decile of all holders (fire-sale pressure propagation).

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 5.9% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year | 0.43% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | -0.21 | 0.19 | -0.02 | -0.23 | 0.24 | 0.24 | 0.03 | 0.19 | 0.03 | -0.15 | 0.01 | -0.10 | -0.06 | 0.27 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.78 | 0.13 | -5.68% | 5.68% | 45.1% |
| 2 | -1.08 | 0.17 | -2.27% | 2.37% | 18.8% |
| 5 | -0.61 | 0.22 | -1.28% | 1.49% | 11.8% |
| 10 | -0.32 | 0.31 | -0.66% | 1.05% | 8.4% |
| 20 | -0.07 | 0.42 | -0.14% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.24 | 0.25 | 0.18 | 0.17 | 0.25 | 0.28 | 0.24 | 0.23 | 0.20 | 0.25 | 0.25 | 0.27 | 0.25 | 0.22 | 0.25 | 0.31 | 0.30 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | -0.58 | -1.19 |
| 2013 | 0.55 | 0.40 | -0.13 |
| 2014 | 0.65 | 1.36 | 0.84 |
| 2015 | 0.33 | 0.61 | 0.17 |
| 2016 | -0.45 | 0.25 | -0.18 |
| 2017 | -0.32 | -0.27 | -0.85 |
| 2018 | 0.53 | 1.81 | 1.33 |
| 2019 | -0.05 | -0.32 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.38 | 0.03 |
