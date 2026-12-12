# rx_sim_txt_rev2

10-K business-text peers (top 10): minus 2-day own-minus-peer residual return (peer-spread reversal).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 5.25 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.73 |
| Sharpe, gross, best half-life | 1.15 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 21.3% |
| cost-model cost a year | 4.20% |
| long leg / short leg excess return a year | 1.84% / 1.05% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | 0.02 | -0.11 | -0.04 | 0.10 | -0.47 | -0.45 | -0.18 | -0.15 | 0.16 | 0.29 | 0.14 | 0.26 | -0.11 | 0.51 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.81 | 1.73 | -8.76% | 11.66% | 92.5% |
| 2 | -1.80 | 1.81 | -3.67% | 7.11% | 56.4% |
| 5 | -0.60 | 1.84 | -1.28% | 4.96% | 39.3% |
| 10 | -0.12 | 1.60 | -0.28% | 3.66% | 29.1% |
| 20 | -0.03 | 1.15 | -0.07% | 2.69% | 21.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.09 | 0.09 | 0.08 | -0.05 | 0.08 | 0.18 | 0.22 | 0.18 | 0.05 | 0.16 | 0.10 | -0.03 | -0.17 | -0.11 | 0.07 | 0.10 | 0.05 | -0.01 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.05 | 3.26 | 2.01 |
| 2013 | 1.00 | 2.14 | 0.59 |
| 2014 | 0.90 | 0.04 | -1.13 |
| 2015 | 0.79 | -0.78 | -1.73 |
| 2016 | 0.48 | 2.83 | 1.68 |
| 2017 | 0.82 | 1.26 | -0.26 |
| 2018 | 1.15 | 0.48 | -0.65 |
| 2019 | 0.06 | 0.77 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.67 | 1.03 |
