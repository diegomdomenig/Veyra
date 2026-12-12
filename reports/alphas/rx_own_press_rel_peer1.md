# rx_own_press_rel_peer1

13F holder-portfolio graph (active filers): propagate the holders' other stocks' 1-session return relative to their SIC2 means.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 3.81 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, best half-life | 1.14 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 27.6% |
| cost-model cost a year | 5.59% |
| long leg / short leg excess return a year | 1.23% / 1.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | -0.01 | -0.01 | 0.05 | 0.02 | 0.16 | 0.26 | 0.07 | -0.01 | -0.08 | -0.15 | -0.08 | -0.12 | 0.06 | 0.12 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.27 | 1.45 | -14.15% | 16.71% | 132.7% |
| 2 | -3.79 | 1.18 | -7.73% | 9.89% | 78.5% |
| 5 | -2.32 | 1.04 | -4.79% | 6.69% | 53.1% |
| 10 | -1.42 | 1.05 | -2.93% | 4.84% | 38.4% |
| 20 | -0.68 | 1.14 | -1.40% | 3.48% | 27.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.20 | -0.03 | -0.14 | 0.04 | 0.20 | 0.01 | -0.13 | 0.04 | 0.04 | -0.01 | -0.13 | -0.03 | 0.12 | 0.15 | 0.15 | -0.00 | 0.11 | 0.03 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 1.29 | -1.01 |
| 2013 | 0.68 | 1.76 | -0.45 |
| 2014 | 1.34 | 2.42 | 0.33 |
| 2015 | 0.43 | 1.13 | -0.33 |
| 2016 | -0.25 | 0.62 | -0.99 |
| 2017 | 0.12 | 0.40 | -1.52 |
| 2018 | 0.10 | 1.34 | -0.35 |
| 2019 | 1.12 | 0.61 | -1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.49 | 0.50 |
