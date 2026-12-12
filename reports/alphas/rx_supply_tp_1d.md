# rx_supply_tp_1d

All trading partners named in filings (customers, suppliers, partners): their industry-relative return today -> the name tomorrow (1-day propagation).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-2.22** |
| Sharpe, net, traded one session later | -2.45 |
| Sharpe, net of the cost model ($100M) | -3.30 |
| annual return, net of 5 bps | -3.32% |
| daily turnover | 24.9% |
| cost-model cost a year | 4.75% |
| long leg / short leg excess return a year | 0.16% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.00 | 0.05 | -0.02 | -0.05 | 0.12 | 0.09 | 0.01 | -0.01 | -0.06 | -0.04 | 0.00 | -0.02 | 0.08 | 0.04 | -2.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.56 | 1.19 | -15.32% | 16.79% | 133.3% |
| 2 | -6.03 | 0.30 | -8.28% | 8.44% | 67.0% |
| 5 | -4.30 | 0.02 | -6.05% | 5.82% | 46.2% |
| 10 | -3.20 | -0.06 | -4.63% | 4.29% | 34.0% |
| 20 | -2.22 | 0.05 | -3.32% | 3.14% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | -0.07 | -0.07 | -0.07 | 0.04 | -0.13 | 0.00 | 0.01 | 0.04 | -0.07 | 0.09 | 0.11 | 0.07 | -0.03 | -0.02 | 0.16 | 0.03 | -0.08 | -0.02 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.53 | 1.00 | -1.73 |
| 2013 | 0.36 | -0.29 | -3.01 |
| 2014 | 0.93 | 0.23 | -2.30 |
| 2015 | -0.14 | 0.68 | -1.17 |
| 2016 | 0.21 | 1.56 | -0.51 |
| 2017 | -0.00 | -1.48 | -3.94 |
| 2018 | 0.50 | -0.48 | -2.44 |
| 2019 | 0.07 | -1.30 | -3.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.39 | 0.10 |
