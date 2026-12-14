# rx_stat_coint

Cointegrated within-SIC2 pairs (Engle-Granger on 252d log price, ADF t <= -3.34, half-life 2-20d, up to 3 pairs per name, re-formed every 21d): minus the mean spread z-score over the name's pairs (revert).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.88% / -0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.17 | -0.09 | 0.05 | -0.02 | -0.01 | -0.48 | -0.08 | -0.23 | -0.07 | 0.12 | 0.21 | 0.17 | 0.12 | -0.13 | 0.29 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 1.28 | -1.59% | 3.47% | 27.5% |
| 2 | 0.02 | 0.75 | 0.02% | 0.64% | 5.1% |
| 5 | 0.02 | 0.62 | 0.03% | 0.49% | 3.9% |
| 10 | -0.04 | 0.48 | -0.05% | 0.42% | 3.3% |
| 20 | -0.20 | 0.26 | -0.27% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.27 | 0.24 | 0.19 | 0.11 | 0.15 | 0.10 | 0.00 | -0.03 | -0.06 | -0.06 | -0.03 | -0.09 | -0.14 | -0.08 | -0.09 | -0.05 | -0.06 | -0.01 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.92 | 1.64 | 1.07 |
| 2013 | 1.02 | 0.35 | -0.30 |
| 2014 | 0.18 | -0.02 | -0.73 |
| 2015 | 0.35 | -0.47 | -1.15 |
| 2016 | 0.63 | 1.31 | 0.74 |
| 2017 | 0.66 | 0.76 | 0.16 |
| 2018 | -0.50 | -0.39 | -0.95 |
| 2019 | 0.40 | 1.11 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.77 | 0.64 |
