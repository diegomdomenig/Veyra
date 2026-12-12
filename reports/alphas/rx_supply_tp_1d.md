# rx_supply_tp_1d

All trading partners named in filings (customers, suppliers, partners): their industry-relative return today -> the name tomorrow (1-day propagation).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.45 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-2.15** |
| Sharpe, net, traded one session later | -2.37 |
| Sharpe, net of the cost model ($100M) | -3.20 |
| annual return, net of 5 bps | -3.29% |
| daily turnover | 24.9% |
| cost-model cost a year | 4.74% |
| long leg / short leg excess return a year | 0.23% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.05 | -0.02 | 0.05 | -0.01 | -0.05 | 0.13 | 0.09 | 0.01 | -0.02 | -0.07 | -0.05 | 0.00 | -0.02 | 0.08 | 0.04 | -2.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.36 | 1.17 | -15.32% | 16.80% | 133.3% |
| 2 | -5.92 | 0.32 | -8.22% | 8.42% | 66.8% |
| 5 | -4.21 | 0.02 | -6.03% | 5.81% | 46.1% |
| 10 | -3.12 | -0.05 | -4.61% | 4.28% | 34.0% |
| 20 | -2.15 | 0.06 | -3.29% | 3.14% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | -0.09 | -0.07 | -0.08 | 0.03 | -0.12 | 0.01 | -0.01 | 0.04 | -0.07 | 0.08 | 0.10 | 0.07 | -0.05 | -0.04 | 0.18 | 0.04 | -0.07 | -0.02 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 0.56 | -2.12 |
| 2013 | 0.37 | 0.21 | -2.40 |
| 2014 | 0.89 | -0.02 | -2.49 |
| 2015 | -0.08 | 0.82 | -0.98 |
| 2016 | 0.20 | 1.63 | -0.37 |
| 2017 | -0.00 | -1.47 | -3.87 |
| 2018 | 0.51 | -0.36 | -2.30 |
| 2019 | 0.06 | -1.39 | -3.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.45 | 0.09 |
