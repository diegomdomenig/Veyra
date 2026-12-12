# rx_sim_txt_rev10_o3

10-K business-text peers outside own SIC3 (top 10): minus 10-day own-minus-peer residual return (peer-spread reversal).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, best half-life | 1.11 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 12.1% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year | 1.41% / 1.03% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | 0.02 | -0.12 | -0.03 | 0.12 | -0.39 | -0.33 | -0.14 | -0.13 | 0.15 | 0.26 | 0.14 | 0.21 | -0.10 | 0.37 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | 1.51 | -2.53% | 5.21% | 41.4% |
| 2 | -0.05 | 1.45 | -0.10% | 2.64% | 21.0% |
| 5 | 0.27 | 1.36 | 0.55% | 1.97% | 15.6% |
| 10 | 0.30 | 1.11 | 0.67% | 1.52% | 12.1% |
| 20 | 0.20 | 0.78 | 0.49% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.27 | 0.33 | 0.32 | 0.27 | 0.23 | 0.16 | 0.16 | 0.15 | 0.13 | 0.08 | 0.11 | -0.00 | -0.17 | -0.14 | -0.06 | -0.06 | -0.06 | -0.08 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 3.31 | 2.43 |
| 2013 | 0.66 | 1.64 | 0.64 |
| 2014 | 0.75 | 0.81 | -0.03 |
| 2015 | 0.20 | -1.09 | -1.79 |
| 2016 | 0.76 | 2.41 | 1.64 |
| 2017 | 0.75 | 0.88 | -0.11 |
| 2018 | 0.51 | -0.32 | -1.05 |
| 2019 | 0.15 | 1.75 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.43 | 0.78 |
