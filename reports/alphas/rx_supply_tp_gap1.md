# rx_supply_tp_gap1

All trading partners named in filings: their industry-relative return today minus the name's own (1-day catch-up gap).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 2.67 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **-0.78** |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 25.4% |
| cost-model cost a year | 5.29% |
| long leg / short leg excess return a year | 0.92% / 0.64% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 64% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | 0.03 | -0.13 | -0.05 | 0.11 | -0.44 | -0.45 | -0.18 | -0.14 | 0.15 | 0.26 | 0.12 | 0.25 | -0.10 | 0.48 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.55 | 1.45 | -14.05% | 16.91% | 134.2% |
| 2 | -3.03 | 1.26 | -6.21% | 8.55% | 67.9% |
| 5 | -1.74 | 1.11 | -3.74% | 5.89% | 46.7% |
| 10 | -1.09 | 0.95 | -2.45% | 4.34% | 34.4% |
| 20 | -0.78 | 0.64 | -1.89% | 3.20% | 25.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | -0.05 | -0.00 | 0.04 | -0.18 | -0.14 | 0.13 | -0.02 | 0.05 | -0.10 | 0.06 | 0.19 | 0.02 | -0.00 | -0.19 | -0.03 | 0.07 | 0.08 | -0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 2.36 | 0.83 |
| 2013 | 1.13 | 0.98 | -0.94 |
| 2014 | 1.67 | -0.89 | -2.25 |
| 2015 | 1.34 | 0.04 | -1.30 |
| 2016 | 0.67 | 3.12 | 1.66 |
| 2017 | 0.60 | 0.20 | -1.27 |
| 2018 | 0.96 | -0.70 | -1.99 |
| 2019 | 0.76 | 0.33 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 1.15 | 1.08 |
